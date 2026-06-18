import os
import sys
# 新增Qt插件路径配置
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = os.path.join(sys.prefix, "Lib", "site-packages", "PyQt5", "Qt5", "plugins", "platforms")
from PyQt5.QtWidgets import (QApplication, QMainWindow, QPushButton, QLabel,
                             QFileDialog, QTextEdit, QVBoxLayout, QWidget, QComboBox)
import sys
from data_tool import load_score_data, get_subject_stat, export_result
from draw_chart import draw_score_hist, draw_class_bar, draw_pass_pie, draw_line_all_subject

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Python学生成绩数据分析可视化系统")
        self.resize(600, 450)
        self.df = None  # 存储加载后的成绩数据

        # 布局控件
        self.widget = QWidget()
        self.setCentralWidget(self.widget)
        self.layout = QVBoxLayout()
        self.widget.setLayout(self.layout)

        # 1.导入文件按钮
        self.btn_load = QPushButton("1.导入Excel成绩文件")
        self.btn_load.clicked.connect(self.load_file)
        self.layout.addWidget(self.btn_load)

        # 科目选择下拉框
        self.combo_sub = QComboBox()
        self.combo_sub.addItems(["语文", "数学", "英语"])
        self.layout.addWidget(QLabel("选择分析科目："))
        self.layout.addWidget(self.combo_sub)

        # 2.统计分析按钮
        self.btn_stat = QPushButton("2.计算成绩统计信息")
        self.btn_stat.clicked.connect(self.calc_stat)
        self.layout.addWidget(self.btn_stat)

        # 3.绘图按钮组
        self.btn_hist = QPushButton("绘制分数分布直方图")
        self.btn_hist.clicked.connect(self.show_hist)
        self.layout.addWidget(self.btn_hist)

        self.btn_bar = QPushButton("绘制班级平均分柱状图")
        self.btn_bar.clicked.connect(self.show_bar)
        self.layout.addWidget(self.btn_bar)

        self.btn_pie = QPushButton("绘制及格率饼图")
        self.btn_pie.clicked.connect(self.show_pie)
        self.layout.addWidget(self.btn_pie)

        self.btn_line = QPushButton("绘制三科对比折线图")
        self.btn_line.clicked.connect(self.show_line)
        self.layout.addWidget(self.btn_line)

        # 4.导出清洗后数据
        self.btn_export = QPushButton("3.导出清洗后的成绩表")
        self.btn_export.clicked.connect(self.save_excel)
        self.layout.addWidget(self.btn_export)

        # 文本输出框，展示统计结果
        self.text_show = QTextEdit()
        self.layout.addWidget(QLabel("运行日志与统计结果："))
        self.layout.addWidget(self.text_show)

    def load_file(self):
        """选择Excel文件导入"""
        file_path, _ = QFileDialog.getOpenFileName(self, "选择成绩Excel", "", "Excel文件(*.xlsx)")
        if not file_path:
            self.text_show.append("未选择文件")
            return
        self.df, flag, msg = load_score_data(file_path)
        self.text_show.append(f"====文件导入结果====\n{msg}")
        if flag:
            self.text_show.append(f"有效数据行数：{len(self.df)}")

    def calc_stat(self):
        """计算当前选中科目的统计指标"""
        if self.df is None:
            self.text_show.append("请先导入成绩文件！")
            return
        sub = self.combo_sub.currentText()
        avg, max_s, min_s, pass_num, pass_rate, fail_num, mid, good = get_subject_stat(self.df, sub)
        info = f"""
===={sub}科目统计结果====
平均分：{avg}
最高分：{max_s}
最低分：{min_s}
及格人数：{pass_num}  不及格人数：{fail_num}
及格率：{pass_rate * 100}%
中等分数(60-80)：{mid}人  优秀(80分以上)：{good}人
"""
        self.text_show.append(info)

    def show_hist(self):
        if self.df is None:
            self.text_show.append("请先导入成绩文件！")
            return
        sub = self.combo_sub.currentText()
        draw_score_hist(self.df, sub)

    def show_bar(self):
        if self.df is None:
            self.text_show.append("请先导入成绩文件！")
            return
        sub = self.combo_sub.currentText()
        draw_class_bar(self.df, sub)

    def show_pie(self):
        if self.df is None:
            self.text_show.append("请先导入成绩文件！")
            return
        sub = self.combo_sub.currentText()
        draw_pass_pie(self.df, sub)

    def show_line(self):
        if self.df is None:
            self.text_show.append("请先导入成绩文件！")
            return
        draw_line_all_subject(self.df)

    def save_excel(self):
        if self.df is None:
            self.text_show.append("请先导入成绩文件！")
            return
        save_path, _ = QFileDialog.getSaveFileName(self, "保存文件", "清洗后成绩.xlsx", "Excel(*.xlsx)")
        if not save_path:
            return
        flag, msg = export_result(self.df, save_path)
        self.text_show.append(f"导出结果：{msg}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())