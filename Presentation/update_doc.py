import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def create_document():
    doc = docx.Document()

    # Page Margins
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

    # Styles & Colors
    PRIMARY = RGBColor(14, 116, 144)    # Dark Teal
    DARK = RGBColor(15, 23, 42)         # Slate 900
    GRAY = RGBColor(71, 85, 105)        # Slate 600
    CODE_BG = "F1F5F9"                  # Slate 100
    OUTPUT_BG = "F0FDF4"                # Light green-gray tint for output box

    # Title Section
    title_p = doc.add_paragraph()
    title_run = title_p.add_run("Streamlit Widgets Presentation & Reference Guide")
    title_run.font.name = "Arial"
    title_run.font.size = Pt(22)
    title_run.font.bold = True
    title_run.font.color.rgb = PRIMARY
    title_p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    sub_p = doc.add_paragraph()
    sub_run = sub_p.add_run("Comprehensive Widget Specifications, Syntax, Code Examples & Interactive Output Behavior")
    sub_run.font.name = "Arial"
    sub_run.font.size = Pt(11)
    sub_run.font.italic = True
    sub_run.font.color.rgb = GRAY

    doc.add_paragraph() # Spacer

    widgets_data = [
        {
            "num": "1",
            "name": "st.text_input",
            "title": "Text Input Widget",
            "usage": "Collects single-line text string input from users (e.g., names, search queries, passwords). Returns the string typed by the user or the default value.",
            "syntax": "st.text_input(label, value=\"\", max_chars=None, key=None, type=\"default\", help=None)",
            "output_desc": "Returns a python `str` object. Triggers app rerun upon pressing Enter or losing field focus.",
            "code": "import streamlit as st\n\nuser_name = st.text_input(\"Enter your name:\", value=\"Student\")\nif user_name:\n    st.success(f\"Hello, {user_name}!\")",
            "rendered_output": "📌 Rendered UI Output:\n[ Input Box ] Label: Enter your name:\n[ Field Value ]: Student\n✅ Output Notification Banner: \"Hello, Student!\"\n\n💡 Small Output / Returned Data:\n• Type: str\n• Value: \"Student\"\n• Associated State: Updates `st.session_state` if key is specified."
        },
        {
            "num": "2",
            "name": "st.slider",
            "title": "Slider Widget",
            "usage": "Allows users to select numerical values or ranges by dragging a slider handle across defined min/max bounds.",
            "syntax": "st.slider(label, min_value=None, max_value=None, value=None, step=None, format=None, key=None)",
            "output_desc": "Returns an `int`, `float`, or `tuple` (if a range slider). Triggers app rerun on handle release.",
            "code": "import streamlit as st\n\nage = st.slider(\"Select your age:\", min_value=1, max_value=100, value=20)\nst.info(f\"Selected Age: {age}\")",
            "rendered_output": "📌 Rendered UI Output:\n[ Slider Control ] Range: 1 to 100\n[ Current Value Indicator ]: 20\nℹ️ Output Notification Banner: \"Selected Age: 20\"\n\n💡 Small Output / Returned Data:\n• Type: int (or float depending on min/max/step)\n• Value: 20\n• Returned Object: 20"
        },
        {
            "num": "3",
            "name": "st.selectbox",
            "title": "Selectbox Widget",
            "usage": "Renders a dropdown menu enabling single-option selection from a sequence of options (list, tuple, numpy array, or pandas series).",
            "syntax": "st.selectbox(label, options, index=0, format_func=special_formatter, key=None)",
            "output_desc": "Returns the currently selected item from options sequence. Type matches selected option element type.",
            "code": "import streamlit as st\n\ncolor = st.selectbox(\"Choose a color:\", [\"Red\", \"Green\", \"Blue\", \"Yellow\"])\nst.write(f\"Selected color: {color}\")",
            "rendered_output": "📌 Rendered UI Output:\n[ Dropdown Selectbox ] Label: Choose a color:\n[ Active Option ]: \"Red\"\n📝 Text Display Output: \"Selected color: Red\"\n\n💡 Small Output / Returned Data:\n• Type: str (matches list item type)\n• Value: \"Red\"\n• Data Returned: 'Red'"
        },
        {
            "num": "4",
            "name": "st.file_uploader",
            "title": "File Uploader Widget",
            "usage": "Displays a drag-and-drop file upload zone allowing users to upload files (CSV, TXT, PNG, PDF, etc.) into the Streamlit server memory.",
            "syntax": "st.file_uploader(label, type=None, accept_multiple_files=False, key=None)",
            "output_desc": "Returns a `UploadedFile` object (inherits from BytesIO) or `None` if no file is uploaded. Returns a list of `UploadedFile` objects if `accept_multiple_files=True`.",
            "code": "import streamlit as st\nimport pandas as pd\n\nuploaded_file = st.file_uploader(\"Upload your CSV file\", type=[\"csv\"])\nif uploaded_file is not None:\n    df = pd.read_csv(uploaded_file)\n    st.dataframe(df)",
            "rendered_output": "📌 Rendered UI Output:\n[ File Dropzone Area ] Button: \"Browse files\" | Accepted: CSV\n[ When Uploaded ]: Displays filename, file size, and remove button [X].\n📊 Interactive Table Output: Displays parsed pandas DataFrame.\n\n💡 Small Output / Returned Data:\n• Type: UploadedFile (BytesIO buffer)\n• Attributes: name ('data.csv'), type ('text/csv'), size (in bytes)\n• Parsed Output Data: pandas.DataFrame (e.g. 5 rows x 3 cols)"
        },
        {
            "num": "5",
            "name": "st.dataframe",
            "title": "Dataframe Display Widget",
            "usage": "Displays interactive, scrollable tables with sorting, column resizing, formatting, and selection support for tabular datasets.",
            "syntax": "st.dataframe(data=None, width=None, height=None, use_container_width=False, hide_index=None, column_config=None)",
            "output_desc": "Renders interactive table UI. In modern Streamlit, when configured with `on_select`, returns row/column selection state object.",
            "code": "import streamlit as st\nimport pandas as pd\n\ndf = pd.DataFrame({\n    \"Name\": [\"Alice\", \"Bob\", \"Charlie\"],\n    \"Score\": [85, 92, 78]\n})\nst.dataframe(df)",
            "rendered_output": "📌 Rendered UI Output:\n[ Interactive Table Container ]\nHeaders | Name    | Score |\nRow 0   | Alice   | 85    |\nRow 1   | Bob     | 92    |\nRow 2   | Charlie | 78    |\nFeatures: Hover highlights, column sorting arrows, double-click copy.\n\n💡 Small Output / Returned Data:\n• Rendered Data: pandas.DataFrame (3 rows, 2 columns)\n• Interactive Data: Row index and cell values sent to browser frontend DOM."
        },
        {
            "num": "6",
            "name": "st.line_chart",
            "title": "Line Chart Widget",
            "usage": "Quickly plots interactive multi-line charts directly from pandas DataFrames, numpy arrays, or dict datasets.",
            "syntax": "st.line_chart(data=None, x=None, y=None, color=None, width=0, height=0, use_container_width=True)",
            "output_desc": "Displays interactive chart component (powered by Altair/Vega-Lite). Returns `DeltaGenerator` visual element.",
            "code": "import streamlit as st\nimport pandas as pd\nimport numpy as np\n\nchart_data = pd.DataFrame(\n    np.random.randn(20, 3),\n    columns=[\"A\", \"B\", \"C\"]\n)\nst.line_chart(chart_data)",
            "rendered_output": "📌 Rendered UI Output:\n[ Interactive Line Chart Graph ]\n• X-Axis: Row index (0 to 19)\n• Y-Axis: Random Gaussian values (-3.0 to +3.0)\n• 3 Multi-colored Lines representing series A, B, and C.\n• Interactive features: Tooltip on cursor hover, zoom & pan toolbar.\n\n💡 Small Output / Returned Data:\n• Input Data Matrix: pandas.DataFrame (20 rows x 3 columns)\n• Returned Object: DeltaGenerator element container."
        }
    ]

    for item in widgets_data:
        # Section Header
        h_p = doc.add_paragraph()
        h_run = h_p.add_run(f"{item['num']}. {item['title']} ({item['name']})")
        h_run.font.name = "Arial"
        h_run.font.size = Pt(14)
        h_run.font.bold = True
        h_run.font.color.rgb = PRIMARY
        h_p.paragraph_format.space_before = Pt(12)
        h_p.paragraph_format.space_after = Pt(4)

        # Meta table / Information box
        table = doc.add_table(rows=4, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        
        # Set column widths
        widths = [Inches(1.5), Inches(5.3)]
        
        labels = ["Widget Name:", "Usage & Purpose:", "Syntax:", "Returned Data / Output:"]
        values = [item['name'], item['usage'], item['syntax'], item['output_desc']]
        
        for row_idx, (label, val) in enumerate(zip(labels, values)):
            row = table.rows[row_idx]
            
            # Cell 0 (Label)
            c0 = row.cells[0]
            c0.width = widths[0]
            p0 = c0.paragraphs[0]
            r0 = p0.add_run(label)
            r0.font.name = "Arial"
            r0.font.size = Pt(9.5)
            r0.font.bold = True
            r0.font.color.rgb = DARK
            
            # Cell 1 (Value)
            c1 = row.cells[1]
            c1.width = widths[1]
            p1 = c1.paragraphs[0]
            r1 = p1.add_run(val)
            r1.font.name = "Arial"
            r1.font.size = Pt(9.5)
            r1.font.color.rgb = DARK

            # Shading for table headers/rows
            shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F8FAFC"/>')
            c0._tc.get_or_add_tcPr().append(shading_elm)

        # Code block
        code_p_head = doc.add_paragraph()
        code_p_head.paragraph_format.space_before = Pt(8)
        code_p_head.paragraph_format.space_after = Pt(2)
        cr_head = code_p_head.add_run("Example Code Implementation:")
        cr_head.font.name = "Arial"
        cr_head.font.size = Pt(10)
        cr_head.font.bold = True
        cr_head.font.color.rgb = DARK

        code_tbl = doc.add_table(rows=1, cols=1)
        code_cell = code_tbl.rows[0].cells[0]
        code_cell.width = Inches(6.8)
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{CODE_BG}"/>')
        code_cell._tc.get_or_add_tcPr().append(shading)
        cp = code_cell.paragraphs[0]
        cp.paragraph_format.space_before = Pt(4)
        cp.paragraph_format.space_after = Pt(4)
        crun = cp.add_run(item['code'])
        crun.font.name = "Consolas"
        crun.font.size = Pt(9.5)
        crun.font.color.rgb = RGBColor(30, 41, 59)

        # Output & Interactive Behavior Box
        out_p_head = doc.add_paragraph()
        out_p_head.paragraph_format.space_before = Pt(6)
        out_p_head.paragraph_format.space_after = Pt(2)
        or_head = out_p_head.add_run("Widget Output & Data Behavior:")
        or_head.font.name = "Arial"
        or_head.font.size = Pt(10)
        or_head.font.bold = True
        or_head.font.color.rgb = PRIMARY

        out_tbl = doc.add_table(rows=1, cols=1)
        out_cell = out_tbl.rows[0].cells[0]
        out_cell.width = Inches(6.8)
        shading_out = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{OUTPUT_BG}"/>')
        out_cell._tc.get_or_add_tcPr().append(shading_out)
        op = out_cell.paragraphs[0]
        op.paragraph_format.space_before = Pt(4)
        op.paragraph_format.space_after = Pt(4)
        orun = op.add_run(item['rendered_output'])
        orun.font.name = "Segoe UI"
        orun.font.size = Pt(9.5)
        orun.font.color.rgb = DARK

        doc.add_paragraph() # Spacer between widgets

    target_path = r'c:\Users\letss\OneDrive\Desktop\Advanced Python\Presentation\Streamlit - Widgets Updated.docx'
    doc.save(target_path)
    print("Successfully updated word document as Streamlit - Widgets Updated.docx!")

if __name__ == "__main__":
    create_document()
