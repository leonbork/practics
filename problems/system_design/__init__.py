"""System Design and API Problems for interview practice."""

from .s3_retrieval import (
    S3API,
    retrieve_all_files_naive,
    retrieve_all_files_optimized,
    retrieve_all_files_with_rate_limiting,
)

__all__ = [
    'S3API',
    'retrieve_all_files_naive',
    'retrieve_all_files_optimized',
    'retrieve_all_files_with_rate_limiting',
]
