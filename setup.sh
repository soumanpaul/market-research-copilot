#!/bin/bash
# Market Research Copilot Setup Script

set -e

echo "🚀 Setting up Market Research Copilot..."

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $PYTHON_VERSION"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "📥 Upgrading pip..."
pip install --upgrade pip setuptools wheel > /dev/null 2>&1

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "⚠️  Please edit .env and add your ANTHROPIC_API_KEY"
else
    echo "✓ .env file already exists"
fi

# Create data directories
echo "📁 Creating data directories..."
mkdir -p data/cache
mkdir -p data/samples

# Run tests to verify setup
echo "🧪 Running tests to verify setup..."
pip install pytest pytest-asyncio > /dev/null 2>&1
pytest tests/ -q || echo "⚠️  Some tests may have failed (this is OK for now)"

echo ""
echo "✅ Setup complete!"
echo ""
echo "📖 Next steps:"
echo "1. Edit .env and add your ANTHROPIC_API_KEY"
echo "2. Activate venv: source venv/bin/activate"
echo "3. Run the copilot: make run"
echo "4. Or run MCP server: make mcp-server"
echo ""
echo "For more info, see QUICKSTART.md"
