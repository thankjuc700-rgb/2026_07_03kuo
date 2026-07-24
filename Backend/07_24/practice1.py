import gradio as gr

# 定義處理函式
def greet(name, intensity):
    # 確保 intensity 轉為整數後進行字串乘法
    return "Hello, " + name + "!" * int(intensity)

# 建立 Interface 實體
demo = gr.Interface(
    fn=greet,
    # 改用元件宣告，設定滑桿最小值 1、最大值 10、預設值 2、步長 1
    inputs=[
        gr.Textbox(label="姓名"), 
        gr.Slider(minimum=1, maximum=10, value=2, step=1, label="驚嘆號強度")
    ],
    outputs=[gr.Textbox(label="輸出結果")],
    examples=[
        ["May", 2], 
        ["郭 xx", 1]
    ]
)

# 啟動服務
if __name__ == "__main__":
    demo.launch()