class ShadowingTest:
	def __init__(self):	
		self.x = 10
		self.y = 50
	def printInfo(self,x):
		print(f"區域變數:{x}")
		print(f"屬性x:{self.x}")
		print(f"屬性y:{self.y}") #python中呼叫屬性只能用self，如同java的this
		return (f"x={(x+50)}")

S = ShadowingTest()
print(S.printInfo(40))

### 重點解析（變數遮蔽 Shadowing 與 `self` 的作用）

# 這段程式碼與畫面上的筆記，示範了當**方法參數（區域變數）**與**物件屬性**名稱重複（都叫做 `x`）時，Python 如何區分兩者：

# * **建立物件與初始化（第 12 行）**：
#   * 執行 `S = ShadowingTest()` 建立物件 `S`，自動觸發 `__init__()`，將物件內部的屬性設為 `self.x = 10` 與 `self.y = 50`（對應中間藍框 `Object S` 下方紅字 `10`、`50`）。
# * **呼叫方法與區域變數（第 13 行 & 第 6～10 行）**：
#   * 執行 `S.printInfo(40)` 時，傳入的數字 `40` 會存入參數 `x` 中。這個 `x` 是只在 `printInfo` 函式執行期間存在的**區域變數**（對應左下角紅色框框裡的 `40`，函式一結束就會被藍筆劃掉銷毀）。
#   * **`x`（不加 `self`）**：直接抓取區域變數的值，因此第 7 行印出 `區域變數:40`，第 10 行計算 `x+50` 時也是拿 `40 + 50` 得到 `90`。
#   * **`self.x` 與 `self.y`（加上 `self`）**：`self` 代表物件自己（如同 Java 的 `this`），用來明確指定要去讀取物件內部的屬性，因此第 8 行會印出 `屬性x:10`，不會被區域變數的 `40` 蓋掉[cite: 10]。

# ### 右下角終端機執行結果
# ```text
# 區域變數:40
# 屬性x:10
# 屬性y:50
# x=90