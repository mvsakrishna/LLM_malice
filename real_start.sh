#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "🧪 Real Experiments Framework"
echo "================================"

if [ -f ".venv/bin/activate" ]; then
    echo "✓ Activating virtual environment..."
    source .venv/bin/activate
else
    echo "✗ Virtual environment not found."
    echo "  Run: python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

if [ -f ".env" ]; then
    echo "✓ Loading environment variables..."
    export $(cat .env | xargs)
else
    echo "⚠️  .env file not found. Copy .env.example to .env and add your API key."
fi

if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "✗ ANTHROPIC_API_KEY not set"
    exit 1
fi

if [ -z "$GROQ_API_KEY" ]; then
    echo "✗ GROQ_API_KEY not set"
    exit 1
fi

if [ -z "$GEMINI_API_KEY" ]; then
    echo "✗ GEMINI_API_KEY not set"
    exit 1
fi

echo "✓ All API keys loaded"

case "${1:-test}" in
    test)
        echo ""
        echo "Running setup tests..."
        PYTHONPATH="$SCRIPT_DIR:$PYTHONPATH" python3 real_experiments/test_setup.py
        ;;
    run)
        echo ""
        echo "Starting real trials..."
        PYTHONPATH="$SCRIPT_DIR:$PYTHONPATH" python3 real_experiments/runner.py
        ;;
    analyze)
        echo ""
        echo "Analyzing latest results..."
        PYTHONPATH="$SCRIPT_DIR:$PYTHONPATH" python3 real_experiments/analysis/__init__.py
        ;;
    *)
        echo "Usage: $0 {test|run|analyze}"
        echo "  test    - Verify setup (no API calls)"
        echo "  run     - Execute real trials (~\$1 cost)"
        echo "  analyze - Analyze latest results"
        exit 1
        ;;
esac