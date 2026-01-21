#!/bin/bash
# Professional test runner script with multiple modes

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🧪 Interview Practice Test Runner${NC}"
echo "=================================="

# Parse arguments
MODE=${1:-all}
VERBOSE=${2:-}

case $MODE in
  all)
    echo -e "${YELLOW}Running all tests...${NC}"
    pytest -v
    ;;
  
  fast)
    echo -e "${YELLOW}Running fast tests only...${NC}"
    pytest -m "not slow" -v
    ;;
  
  coverage)
    echo -e "${YELLOW}Running tests with coverage report...${NC}"
    pytest --cov=problems --cov=data_structures \
           --cov-report=html \
           --cov-report=term-missing \
           --cov-branch
    echo -e "${GREEN}✅ Coverage report generated in htmlcov/index.html${NC}"
    ;;
  
  parallel)
    echo -e "${YELLOW}Running tests in parallel...${NC}"
    pytest -n auto -v
    ;;
  
  easy)
    echo -e "${YELLOW}Running easy problems...${NC}"
    pytest -m easy -v
    ;;
  
  medium)
    echo -e "${YELLOW}Running medium problems...${NC}"
    pytest -m medium -v
    ;;
  
  arrays)
    echo -e "${YELLOW}Running array problems...${NC}"
    pytest -m arrays -v
    ;;
  
  dp)
    echo -e "${YELLOW}Running dynamic programming problems...${NC}"
    pytest -m dp -v
    ;;
  
  report)
    echo -e "${YELLOW}Generating HTML test report...${NC}"
    pytest --html=report.html --self-contained-html
    echo -e "${GREEN}✅ Report generated: report.html${NC}"
    ;;
  
  benchmark)
    echo -e "${YELLOW}Running performance benchmarks...${NC}"
    pytest --benchmark-only -v
    ;;
  
  watch)
    echo -e "${YELLOW}Running tests in watch mode...${NC}"
    pytest-watch -- -v
    ;;
  
  clean)
    echo -e "${YELLOW}Cleaning test artifacts...${NC}"
    rm -rf .pytest_cache htmlcov .coverage coverage.xml report.html
    find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
    echo -e "${GREEN}✅ Cleaned${NC}"
    ;;
  
  *)
    echo -e "${RED}Unknown mode: $MODE${NC}"
    echo ""
    echo "Usage: ./run_tests.sh [mode]"
    echo ""
    echo "Available modes:"
    echo "  all        - Run all tests (default)"
    echo "  fast       - Run tests excluding slow ones"
    echo "  coverage   - Run with coverage report"
    echo "  parallel   - Run tests in parallel"
    echo "  easy       - Run easy problems only"
    echo "  medium     - Run medium problems only"
    echo "  arrays     - Run array problems"
    echo "  dp         - Run dynamic programming problems"
    echo "  report     - Generate HTML test report"
    echo "  benchmark  - Run performance benchmarks"
    echo "  watch      - Run tests in watch mode"
    echo "  clean      - Clean test artifacts"
    exit 1
    ;;
esac

echo ""
echo -e "${GREEN}✅ Done!${NC}"
