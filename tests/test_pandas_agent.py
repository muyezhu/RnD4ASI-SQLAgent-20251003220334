import pytest
import pandas as pd
import os
from app.backend.app import execute_pandas_code
import tempfile


class TestPandasAgent:
    """Test suite for Python Pandas code execution functionality."""
    
    @pytest.fixture
    def sample_csv_file(self):
        """Create a temporary CSV file for testing."""
        df = pd.DataFrame({
            'id': [1, 2, 3, 4, 5],
            'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
            'age': [25, 30, 35, 40, 45],
            'salary': [50000, 60000, 70000, 80000, 90000],
            'department': ['IT', 'HR', 'IT', 'Finance', 'HR']
        })
        
        fd, path = tempfile.mkstemp(suffix='.csv')
        os.close(fd)
        df.to_csv(path, index=False)
        yield path
        os.unlink(path)
    
    @pytest.fixture
    def sample_parquet_file(self):
        """Create a temporary Parquet file for testing."""
        df = pd.DataFrame({
            'product': ['A', 'B', 'C', 'A', 'B'],
            'quantity': [10, 20, 15, 5, 8],
            'price': [100.0, 200.0, 150.0, 100.0, 200.0],
            'date': pd.date_range('2023-01-01', periods=5)
        })
        
        fd, path = tempfile.mkstemp(suffix='.parquet')
        os.close(fd)
        df.to_parquet(path, index=False)
        yield path
        os.unlink(path)
    
    def test_execute_pandas_simple_filter(self, sample_csv_file):
        """Test simple filtering operation."""
        code = "df = df[df['age'] > 30]"
        result_df, error = execute_pandas_code(code, sample_csv_file, 'csv')
        
        assert error is None
        assert result_df is not None
        assert len(result_df) == 3
        assert all(result_df['age'] > 30)
    
    def test_execute_pandas_groupby_aggregation(self, sample_csv_file):
        """Test groupby and aggregation."""
        code = """
result = df.groupby('department').agg({
    'salary': 'mean',
    'age': 'mean'
}).reset_index()
"""
        result_df, error = execute_pandas_code(code, sample_csv_file, 'csv')
        
        assert error is None
        assert result_df is not None
        assert 'department' in result_df.columns
        assert len(result_df) == 3  # IT, HR, Finance
    
    def test_execute_pandas_column_creation(self, sample_csv_file):
        """Test creating new columns."""
        code = """
df['bonus'] = df['salary'] * 0.1
df['full_name'] = df['name'].str.upper()
"""
        result_df, error = execute_pandas_code(code, sample_csv_file, 'csv')
        
        assert error is None
        assert result_df is not None
        assert 'bonus' in result_df.columns
        assert 'full_name' in result_df.columns
        assert result_df['bonus'].iloc[0] == 5000  # 10% of 50000
        assert result_df['full_name'].iloc[0] == 'ALICE'
    
    def test_execute_pandas_sorting(self, sample_csv_file):
        """Test sorting operations."""
        code = "result = df.sort_values('salary', ascending=False).head(3)"
        result_df, error = execute_pandas_code(code, sample_csv_file, 'csv')
        
        assert error is None
        assert result_df is not None
        assert len(result_df) == 3
        assert result_df['salary'].iloc[0] == 90000  # Highest salary
    
    def test_execute_pandas_with_numpy(self, sample_csv_file):
        """Test using numpy functions."""
        code = """
df['log_salary'] = np.log(df['salary'])
df['age_squared'] = np.power(df['age'], 2)
"""
        result_df, error = execute_pandas_code(code, sample_csv_file, 'csv')
        
        assert error is None
        assert result_df is not None
        assert 'log_salary' in result_df.columns
        assert 'age_squared' in result_df.columns
    
    def test_execute_pandas_datetime_operations(self, sample_parquet_file):
        """Test datetime operations."""
        code = """
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
result = df[df['month'] == 1]
"""
        result_df, error = execute_pandas_code(code, sample_parquet_file, 'parquet')
        
        assert error is None
        assert result_df is not None
        assert 'year' in result_df.columns
        assert 'month' in result_df.columns
        assert all(result_df['month'] == 1)
    
    def test_execute_pandas_pivot_table(self, sample_parquet_file):
        """Test pivot table creation."""
        code = """
result = pd.pivot_table(
    df, 
    values='quantity', 
    index='product', 
    aggfunc='sum'
).reset_index()
"""
        result_df, error = execute_pandas_code(code, sample_parquet_file, 'parquet')
        
        assert error is None
        assert result_df is not None
        assert 'product' in result_df.columns
        assert 'quantity' in result_df.columns
    
    def test_execute_pandas_error_handling(self, sample_csv_file):
        """Test error handling for invalid code."""
        code = "df['new_col'] = df['nonexistent_column'] * 2"
        result_df, error = execute_pandas_code(code, sample_csv_file, 'csv')
        
        assert error is not None
        assert "nonexistent_column" in error
        assert result_df is None
    
    def test_execute_pandas_empty_result(self, sample_csv_file):
        """Test handling of empty results."""
        code = "df = df[df['age'] > 100]"  # No one is over 100
        result_df, error = execute_pandas_code(code, sample_csv_file, 'csv')
        
        assert error is None
        assert result_df is not None
        assert len(result_df) == 0
    
    def test_execute_pandas_complex_query(self, sample_csv_file):
        """Test complex multi-step query."""
        code = """
# Filter high earners
high_earners = df[df['salary'] > 60000]

# Calculate department statistics
dept_stats = high_earners.groupby('department').agg({
    'salary': ['mean', 'count'],
    'age': 'mean'
})

# Flatten column names
dept_stats.columns = ['_'.join(col).strip() for col in dept_stats.columns.values]
dept_stats = dept_stats.reset_index()

result = dept_stats
"""
        result_df, error = execute_pandas_code(code, sample_csv_file, 'csv')
        
        assert error is None
        assert result_df is not None
        assert 'department' in result_df.columns
    
    def test_execute_pandas_file_not_found(self):
        """Test handling of non-existent file."""
        code = "df = df.head()"
        result_df, error = execute_pandas_code(code, '/non/existent/file.csv', 'csv')
        
        assert error is not None
        assert "not found" in error.lower()
        assert result_df is None
    
    def test_execute_pandas_unsupported_file_type(self, sample_csv_file):
        """Test handling of unsupported file types."""
        code = "df = df.head()"
        result_df, error = execute_pandas_code(code, sample_csv_file, 'xyz')
        
        assert error is not None
        assert "Unsupported file type" in error
        assert result_df is None
    
    def test_execute_pandas_invalid_python_syntax(self, sample_csv_file):
        """Test handling of syntax errors."""
        code = "df = df[df['age' > 30]"  # Missing closing bracket
        result_df, error = execute_pandas_code(code, sample_csv_file, 'csv')
        
        assert error is not None
        assert "Error executing Pandas code" in error
        assert result_df is None
    
    def test_execute_pandas_non_dataframe_result(self, sample_csv_file):
        """Test handling when code doesn't produce a DataFrame."""
        code = "result = df['age'].mean()"  # Returns a scalar, not DataFrame
        result_df, error = execute_pandas_code(code, sample_csv_file, 'csv')
        
        assert error is not None
        assert "did not produce a DataFrame" in error
        assert result_df is None


# Integration tests with Flask app would go here, testing the /query endpoint
# with agent_type='python_pandas'