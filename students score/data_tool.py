import pandas as pd

def load_score_data(file_path):
    """
    1.读取成绩Excel文件
    2.清洗数据：删除空值、过滤0~100以外的异常分数
    """
    try:
        # 读取表格
        df = pd.read_excel(file_path)
        # 删除存在空单元格的整行
        df = df.dropna(axis=0, how="any")
        # 定义所有科目
        subjects = ["语文", "数学", "英语"]
        # 过滤分数范围 0<=分数<=100
        for sub in subjects:
            df = df[(df[sub] >= 0) & (df[sub] <= 100)]
        return df, True, "数据加载清洗完成"
    except Exception as e:
        return None, False, f"加载失败：{str(e)}"


def get_subject_stat(df, subject_name):
    """
    单科目统计：平均分、最高分、最低分、及格人数、及格率、分数段人数
    返回：平均值、最高分、最低分、及格人数、及格率、不及格人数、中等(60-80)、优秀(80+)
    """
    data = df[subject_name]
    avg_score = round(data.mean(), 2)
    max_score = data.max()
    min_score = data.min()
    total = len(data)
    pass_num = len(df[df[subject_name] >= 60])
    fail_num = total - pass_num
    pass_rate = round(pass_num / total, 3)

    # 分数段划分
    mid = len(df[(df[subject_name] >= 60) & (df[subject_name] < 80)])
    good = len(df[df[subject_name] >= 80])
    return avg_score, max_score, min_score, pass_num, pass_rate, fail_num, mid, good


def export_result(df, save_path):
    """清洗后的成绩导出为新Excel"""
    try:
        df.to_excel(save_path, index=False)
        return True, "导出成功"
    except Exception as e:
        return False, f"导出失败：{str(e)}"