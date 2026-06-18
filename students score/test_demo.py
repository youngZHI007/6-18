from data_tool import load_score_data, get_subject_stat
from draw_chart import draw_score_hist, draw_class_bar, draw_pass_pie, draw_line_all_subject

# 1.加载数据
df, ok, msg = load_score_data("score.xlsx")
print(msg)
print("清洗后数据：")
print(df)

# 2.语文成绩统计
stat = get_subject_stat(df, "语文")
print("语文统计：", stat)

# 3.绘图
draw_score_hist(df, "语文")
draw_class_bar(df, "语文")
draw_pass_pie(df, "语文")
draw_line_all_subject(df)