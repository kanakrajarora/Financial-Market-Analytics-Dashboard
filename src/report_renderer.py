from pathlib import Path

from jinja2 import Environment, FileSystemLoader


class HTMLReport:

    def __init__(self):

        self.env = Environment(

            loader=FileSystemLoader("reports")

        )

    def render(self,report_data):

        template=self.env.get_template(

            "report_template.html"

        )

        html=template.render(**report_data)

        output=Path("reports/report.html")

        output.write_text(

            html,

            encoding="utf-8"

        )

        return output