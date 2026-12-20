# BankLab • Financial Analytics

**How much does the choice of sample change the result?** Explore RBL Bank, IDFC First Bank, Axis Bank and HDFC Bank over two overlapping windows ending 18 December 2026. Try new portfolio weights, refit a bank model and test a moving-average strategy with transaction costs.

![BankLab market overview with growth of ₹100 and the five-year allocation](docs/overview.png)

[Classroom demonstration](DEMO.md) · [Methods and reproducibility](docs/RESEARCH.md) · [Original notebooks](notebooks) · [Submitted results](results)

## Open the app

**On a computer** — Download [index.html](index.html) using GitHub's **Download raw file** button. Open the saved file in Chrome or Edge. The page includes the charts, source tables, Excel files, calculations and fonts. It works without a server or network. GitHub's file preview displays source or a size warning.

**For the instructor** — Use the private Streamlit invitation to open the interactive app. Sign in with the invited email. Select **Demo guide** to move between six examples. The app has no trading connection and saves no personal portfolio.

## Upload to GitHub

1. Extract the project ZIP on your computer. Locate the directory containing this README, `streamlit_app.py`, `requirements.txt` and `index.html`.
2. In [GitHub](https://github.com/new), create **bank-lab**. Choose **Private**. Leave README, licence and .gitignore initialisation off.
3. Use **uploading an existing file** in the empty repository. Drag the extracted files and folders together into the upload area. Keep the project files at the top level. Do not upload the ZIP or drag the enclosing folder. The two archives named `charts.zip` inside results stay zipped.
4. Commit to **main**. Check that this page displays with the screenshot and that the three files from step 1 are at the top level. The screenshot also confirms the docs folder was uploaded.

## Give the instructor a private app link

1. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) with your GitHub account. Grant access to the private repository. If the repo is missing, check private repository permissions in Streamlit account settings.
2. Select **Create app** and the option to deploy your own app from GitHub. Enter the following settings.

| Field | Value |
|---|---|
| Repository | Your GitHub username followed by `/bank-lab` |
| Branch | `main` |
| Main file path | `streamlit_app.py` |
| Advanced settings → Python | 3.12 |
| Secrets | Leave blank |

3. Select **Deploy**. Verify the five-year overview appears and open **Data library** to check the workbook download.
4. In the app's sharing settings, verify **Only specific people can view this app**. In **Share**, invite the instructor's email as a viewer. Send the generated `.streamlit.app` URL. Accessing the private app requires signing in with the invited email. A GitHub collaborator invitation is unnecessary for a viewer.
5. Test the link in a private browser window. A signed-out visitor should encounter a sign-in page. An authorised viewer can read and download the underlying results. Anyone who receives the offline HTML can also access those results.

If the course requires **source code access**, submit the private GitHub URL separately and arrange access under the course's policy. A private URL alone grants no access. For an offline hand-in, supply the complete project ZIP through the course portal.

### Troubleshooting

- **The browser shows code** — Open the deployed URL or the downloaded HTML on your computer.
- **File missing** — Check the branch, spelling and capitalisation. Keep the entry point, HTML and requirements together. These three files alone are sufficient to run the private app.
- **The cloud account cannot create another private app** — Use the offline HTML or run the commands below for a local demonstration. Retain the private repository setting.
- **The original results seem unchanged** — Scenario controls affect their own section. Overview, Compare and Data library always show the coursework snapshot.
- **No classroom internet** — Double-click the downloaded HTML. If your browser blocks downloads inside an embedded app, use the standalone file for exports.

## Run locally with Python 3.12

From the extracted directory, run the following in a terminal.

```bash
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Only Streamlit is required for the hosted view. The [research guide](docs/RESEARCH.md) explains how to rebuild, rerun the Python analyses and test the interface. After editing source files, rebuild and commit the updated HTML as well.

[GitHub upload instructions](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository) · [Streamlit deployment](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy) · [Viewer access](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app)
