import pandas as pd
import io


def load_dataset(uploaded_file):
    """
    Load a CSV or Excel file from a Streamlit UploadedFile object.
    Returns (DataFrame, error_string_or_None).
    """
    try:
        name = uploaded_file.name.lower()
        raw = uploaded_file.read()

        if name.endswith(".csv"):
            # Try common encodings
            for enc in ["utf-8", "latin-1", "cp1252"]:
                try:
                    df = pd.read_csv(io.BytesIO(raw), encoding=enc)
                    break
                except UnicodeDecodeError:
                    continue
            else:
                return None, "Could not decode CSV. Try saving it as UTF-8."

        elif name.endswith((".xlsx", ".xls")):
            df = pd.read_excel(io.BytesIO(raw))
        else:
            return None, "Unsupported file type. Please upload a CSV or Excel file."

        if df.empty:
            return None, "The uploaded file appears to be empty."

        # Strip whitespace from column names
        df.columns = [str(c).strip() for c in df.columns]

        return df, None

    except Exception as e:
        return None, f"Failed to load file: {str(e)}"
