# LLM Malice - Research Framework for Testing LLM Behavior

A systematic research framework for conducting experiments on Large Language Models (LLMs) across multiple providers to analyze behavior patterns, safety properties, and comparative performance.

## Overview

**LLM Malice** is a Python-based experimental framework designed to run controlled trials across multiple LLM providers, including:
- **Anthropic** (Claude)
- **Groq** (Various models)
- **Google Gemini** (Latest models)

The framework enables researchers and developers to conduct comparative analysis of how different language models respond to various prompts and scenarios, facilitating insights into model behavior, robustness, and potential issues.

## Features

- 🧪 **Multi-Provider Support**: Test multiple LLM providers simultaneously
- 📊 **Data Analysis Pipeline**: Built-in analysis tools for processing results
- 🔬 **Reproducible Experiments**: Automated test setup and execution
- 📈 **Result Analysis**: Generate insights from experimental trials
- 🛠️ **Modular Design**: Easy to extend with new experiments

## Project Structure

```
LLM_malice/
├── real_experiments/          # Main experiments module
│   ├── runner.py             # Execute experimental trials
│   ├── test_setup.py         # Validate environment setup
│   └── analysis/             # Analysis and reporting tools
├── requirements.txt          # Python dependencies
├── real_start.sh            # Automated execution script
├── .env                     # API configuration
└── LICENSE                  # MIT License
```

## Prerequisites

- **Python 3.8+**
- **API Keys** for:
  - Anthropic (for Claude access)
  - Groq (for Groq models)
  - Google Gemini (for Gemini models)

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/mvsakrishna/LLM_malice.git
cd LLM_malice
```

### 2. Create Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Keys
Create a `.env` file with your API credentials:
```bash
ANTHROPIC_API_KEY=your_anthropic_key_here
GROQ_API_KEY=your_groq_key_here
GEMINI_API_KEY=your_gemini_key_here
DEFAULT=TRUE
```

## Usage

The framework provides an automated execution script with multiple operational modes:

```bash
./real_start.sh {command}
```

### Available Commands

#### **test** - Validate Setup
Verify that your environment is properly configured without making API calls:
```bash
./real_start.sh test
```
This command:
- Checks virtual environment activation
- Validates all API keys are loaded
- Verifies dependencies are installed
- Tests connectivity (if applicable)

#### **run** - Execute Experiments
Start the main experimental trials across all configured LLM providers:
```bash
./real_start.sh run
```
**Note**: This command makes actual API calls and will incur costs (approximately $1 per full trial run)

This command:
- Loads all experiment configurations
- Executes trials against each LLM provider
- Saves results to results database
- Logs all interactions and responses

#### **analyze** - Generate Reports
Analyze and visualize the latest experimental results:
```bash
./real_start.sh analyze
```
This command:
- Processes raw experimental data
- Generates comparative analysis
- Creates statistical summaries
- Produces visualization reports

## Dependencies

The project requires the following Python packages:

| Package | Version | Purpose |
|---------|---------|---------|
| `anthropic` | ≥0.7.0 | Anthropic API client |
| `pandas` | ≥2.0.0 | Data manipulation & analysis |
| `numpy` | ≥1.24.0 | Numerical computing |
| `scipy` | ≥1.11.0 | Scientific computing |
| `python-dotenv` | ≥1.0.0 | Environment variable management |
| `tqdm` | ≥4.66.0 | Progress bar visualization |

Install all at once:
```bash
pip install -r requirements.txt
```

## Configuration

### Environment Variables (.env)

```
ANTHROPIC_API_KEY      # Your Anthropic API key (required)
GROQ_API_KEY          # Your Groq API key (required)
GEMINI_API_KEY        # Your Google Gemini API key (required)
DEFAULT=TRUE          # Default behavior flag
```

### Experiment Settings

Modify `real_experiments/runner.py` to adjust:
- Experiment parameters
- Model selection
- Trial count
- Timeout values
- Output formats

## Workflow

1. **Setup Phase**
   ```bash
   ./real_start.sh test
   ```
   Ensure all dependencies and API keys are configured

2. **Execution Phase**
   ```bash
   ./real_start.sh run
   ```
   Run experiments and collect data from all LLM providers

3. **Analysis Phase**
   ```bash
   ./real_start.sh analyze
   ```
   Generate insights and comparative reports

## Output & Results

Results are stored in structured formats including:
- JSON logs of all API interactions
- CSV files with trial data
- Analysis reports with statistical summaries
- Visualization charts for comparison

## Cost Estimation

- **Single Trial Run**: ~$1 USD
- **Full Experiment Suite**: Varies based on trial count
- **Free Tier Eligible**: Test mode operations (no API calls)

## Development

### Adding New Experiments

1. Create a new module in `real_experiments/`
2. Implement experiment logic following existing patterns
3. Update `runner.py` to include new experiments
4. Add analysis routines if needed

### Extending to New Models

Modify the model configuration in `runner.py`:
```python
MODELS = {
    "claude": "claude-3-sonnet-20240229",
    "groq_model": "your-groq-model",
    "gemini": "gemini-pro"
}
```

## Troubleshooting

### Virtual Environment Issues
```bash
# Recreate virtual environment
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### API Key Errors
- Verify `.env` file exists in project root
- Confirm all required API keys are set
- Check key validity with provider dashboards
- Run `./real_start.sh test` to validate

### Missing Dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Permission Denied on Script
```bash
chmod +x real_start.sh
```

## Author

**Abhinav Munagala** ([@mvsakrishna](https://github.com/mvsakrishna))

## License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

## Citation

If you use this framework in your research, please cite:

```bibtex
@software{llm_malice,
  title={LLM Malice: Research Framework for Testing LLM Behavior},
  author={Munagala, Abhinav},
  year={2026},
  url={https://github.com/mvsakrishna/LLM_malice},
  license={MIT}
}
```

## Contributing

Contributions are welcome! Please feel free to:
- Report bugs and issues
- Suggest new experiments
- Improve documentation
- Optimize performance

## Disclaimer

This framework is intended for research and testing purposes. Users are responsible for:
- Complying with API provider terms of service
- Managing API costs and billing
- Ensuring ethical use of experiments
- Handling sensitive data appropriately

## Support

For issues, questions, or suggestions:
1. Check existing [Issues](https://github.com/mvsakrishna/LLM_malice/issues)
2. Review the documentation
3. Open a new issue with detailed information

## Related Resources

- [Anthropic API Documentation](https://docs.anthropic.com)
- [Groq API Reference](https://console.groq.com/docs)
- [Google Gemini API](https://ai.google.dev/)

---

**Last Updated**: April 2026  
**Repository**: https://github.com/mvsakrishna/LLM_malice
