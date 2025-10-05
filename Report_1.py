import tkinter as tk
from tkinter import messagebox

def determinant(matrix):
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]
    det = 0
    for i in range(n):
        minor = [row[:i] + row[i+1:] for row in matrix[1:]]
        s = -1 if i % 2 else 1
        det += s * matrix[0][i] * determinant(minor)
    return det

def inv_matrix_det(matrix, det):
    n = len(matrix)
    if n == 1:
        return [[1 / det]]
    if n == 2:
        return [
            [matrix[1][1]/det, -matrix[0][1]/det],
            [-matrix[1][0]/det, matrix[0][0]/det]
        ]
    cof = []
    for i in range(n):
        cof_row = []
        for j in range(n):
            minor = []
            for r_idx in range(n):
                if r_idx == i:
                    continue
                min_r = []
                for c_idx in range(n):
                    if c_idx == j:
                        continue
                    min_r.append(matrix[r_idx][c_idx])
                minor.append(min_r)
            s = (-1) ** (i + j)
            c = s * determinant(minor)
            cof_row.append(c)
        cof.append(cof_row)
    adj = [[cof[j][i] / det for j in range(n)] for i in range(n)]
    return adj

def gj_inverse(matrix):
    n = len(matrix)
    copy = [[float(i == j) for j in range(n)] for i in range(n)]
    aug = [matrix[i] + copy[i] for i in range(n)]
    for i in range(n):
        piv = aug[i][i]
        if piv == 0:
            for k in range(i + 1, n):
                if aug[k][i] != 0:
                    aug[i], aug[k] = aug[k], aug[i]
                    piv = aug[i][i]
                    break
            else:
                raise ValueError("역행렬이 존재하지 않습니다")
        for j in range(2 * n):
            aug[i][j] /= piv
        for k in range(n):
            if k == i:
                continue
            f = aug[k][i]
            for j in range(2 * n):
                aug[k][j] -= f * aug[i][j]
    inverse = [row[n:] for row in aug]
    return inverse

def matrix_equal(m1, m2, tol=1e-6):
    n = len(m1)
    for i in range(n):
        for j in range(n):
            if abs(m1[i][j] - m2[i][j]) > tol:
                return False
    return True

def main():
    try:
        n = int(entry_n.get())
        matrix = []
        for i in range(n):
            row = []
            for j in range(n):
                val = entries[i][j].get()
                row.append(float(val))
            matrix.append(row)
        det = determinant(matrix)
        if det == 0:
            messagebox.showerror("오류", "역행렬이 존재하지 않습니다")
            return
        inv_det = inv_matrix_det(matrix, det)
        inv_gj = gj_inverse(matrix)
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, "[행렬식 방식 결과]\n")
        for row in inv_det:
            result_text.insert(tk.END, "  " + " ".join(f"{x:8.3f}" for x in row) + "\n")
        result_text.insert(tk.END, "\n[가우스-조르당 방식 결과]\n")
        for row in inv_gj:
            result_text.insert(tk.END, "  " + " ".join(f"{x:8.3f}" for x in row) + "\n")
        same = matrix_equal(inv_det, inv_gj)
        result_text.insert(tk.END, "\n[결과 비교]\n")
        if same:
            result_text.insert(tk.END, "두 방법의 결과가 동일합니다.\n")
        else:
            result_text.insert(tk.END, "두 방법의 결과가 다릅니다.\n")
    except ValueError:
        messagebox.showerror("입력 오류", "숫자만 입력하세요.")
    except Exception as e:
        messagebox.showerror("오류", str(e))

def create_matrix_entries():
    for widget in matrix_frame.winfo_children():
        widget.destroy()
    try:
        n = int(entry_n.get())
        if n <= 0:
            raise ValueError
    except:
        messagebox.showerror("입력 오류", "양의 정수를 입력하세요.")
        return
    global entries
    entries = []
    for i in range(n):
        row_entries = []
        for j in range(n):
            e = tk.Entry(matrix_frame, width=6, justify="center")
            e.grid(row=i, column=j, padx=3, pady=3)
            row_entries.append(e)
        entries.append(row_entries)

root = tk.Tk()
root.title("역행렬 계산기")

tk.Label(root, text="행렬 크기 n 입력:").pack()
entry_n = tk.Entry(root, width=10, justify="center")
entry_n.pack()

tk.Button(root, text="입력창 생성", command=create_matrix_entries).pack(pady=5)

matrix_frame = tk.Frame(root)
matrix_frame.pack()

tk.Button(root, text="두 방법으로 계산 및 비교", command=main).pack(pady=5)

result_text = tk.Text(root, width=70, height=20)
result_text.pack(pady=10)

root.mainloop()

# 테스트 케이스
#
# 4 3 2 1
# 3 2 1 2
# 2 1 3 1
# 1 2 1 4