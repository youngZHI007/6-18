import matplotlib.pyplot as plt
import seaborn as sns

# 全局设置：解决图表中文乱码
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False


def draw_score_hist(df, subject):
    """绘制单科分数分布直方图"""
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x=subject, bins=10, color="#409EFF")
    plt.title(f"{subject}成绩分数分布直方图")
    plt.xlabel("分数")
    plt.ylabel("学生人数")
    plt.show()


def draw_class_bar(df, subject):
    """各班单科平均分对比柱状图"""
    plt.figure(figsize=(7, 5))
    class_avg = df.groupby("班级")[subject].mean()
    class_avg.plot(kind="bar", color="#67C23A")
    plt.title(f"各班{subject}平均分对比")
    plt.xlabel("班级")
    plt.ylabel("平均分")
    plt.xticks(rotation=0)
    plt.show()


def draw_pass_pie(df, subject):
    """及格/不及格人数饼图"""
    pass_count = len(df[df[subject] >= 60])
    fail_count = len(df[df[subject] < 60])
    label = ["及格", "不及格"]
    num = [pass_count, fail_count]
    plt.figure(figsize=(5, 5))
    plt.pie(num, labels=label, autopct="%1.1f%%", colors=["#00CED1", "#F56C6C"])
    plt.title(f"{subject}及格占比")
    plt.show()


def draw_line_all_subject(df):
    """各班三科平均分折线对比图"""
    plt.figure(figsize=(9, 6))
    group = df.groupby("班级")[["语文", "数学", "英语"]].mean()
    group.plot(marker="o")
    plt.title("各班三科平均分对比折线图")
    plt.xlabel("班级")
    plt.ylabel("平均分")
    plt.show()