from transformers import pipeline

# 加载BERT模型
classifier = pipeline('zero-shot-classification', model='facebook/bart-large-mnli')

# 定义意图分类标签
labels = ["技术支持", "订单查询", "投诉处理", "常见问题", "其他"]

def classify_intent(user_input):
    result = classifier(user_input, candidate_labels=labels)
    return result['labels'][0]
