# python3 -m venv llms
# . llms/bin/activate
pip install ipykernel
pip install jupyterlab
pip install --upgrade jupyter
pip install --upgrade ipywidgets
pip install jupyter_contrib_nbextensions
pip install lean
python -m ipykernel install --user --name=llms
pip install pandas
pip install scipy
pip install matplotlib
pip install git+https://github.com/amazon-science/chronos-forecasting.git
pip install typer typer_config
pip install gluonts[torch]
pip install yfinance 

pip install sphinx
pip install sphinx-themes
pip install sphinxcontrib-bibtex
pip install graphviz
pip install plantuml
pip install docutils
pip install pygments

pip install sphinxcontrib-fulltoc
