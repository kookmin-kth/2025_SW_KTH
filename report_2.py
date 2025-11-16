import tkinter as tk
from tkinter import ttk, scrolledtext

A = [1, 2, 3, 4, 5]
N = 5
matrix = [[0]*N for _ in range(N)]
entries = []

def ref(R):
    for i in range(N):
        if R[i][i] != 1:
            return False
    return True

def sym(R):
    for i in range(N):
        for j in range(N):
            if R[i][j] != R[j][i]:
                return False
    return True

def tra(R):
    for i in range(N):
        for j in range(N):
            if R[i][j] == 1:
                for k in range(N):
                    if R[j][k] == 1 and R[i][k] != 1:
                        return False
    return True

def cls(R):
    classes = []
    visited = set()
    for i in range(N):
        if i not in visited:
            ec = []
            for j in range(N):
                if R[i][j] == 1:
                    ec.append(A[j])
                    visited.add(j)
            classes.append(ec)
    return classes

def rcl(R):
    c = [row[:] for row in R]
    for i in range(N):
        c[i][i] = 1
    return c

def scl(R):
    c = [row[:] for row in R]
    for i in range(N):
        for j in range(N):
            if c[i][j] == 1:
                c[j][i] = 1
    return c

def tcl(R):
    c = [row[:] for row in R]
    for k in range(N):
        for i in range(N):
            for j in range(N):
                if c[i][k] == 1 and c[k][j] == 1:
                    c[i][j] = 1
    return c

def pm(R):
    res = ""
    for row in R:
        res += ' '.join(map(str, row)) + "\n"
    return res

def tog(r, c):
    matrix[r][c] = 1 - matrix[r][c]
    entries[r][c].config(
        text=str(matrix[r][c]),
        bg="lightblue" if matrix[r][c] == 1 else "white"
    )

def clr():
    for i in range(N):
        for j in range(N):
            matrix[i][j] = 0
            entries[i][j].config(text="0", bg="white")
    txt.delete(1.0, tk.END)

def idt():
    clr()
    for i in range(N):
        matrix[i][i] = 1
        entries[i][i].config(text="1", bg="lightblue")

def run():
    txt.delete(1.0, tk.END)
    R = [row[:] for row in matrix]
    
    out = "="*60 + "\n"
    out += "입력된 관계 행렬:\n"
    out += "="*60 + "\n"
    out += pm(R) + "\n"
    
    r = ref(R)
    s = sym(R)
    t = tra(R)
    
    out += f"반사 관계: {r}\n"
    out += f"대칭 관계: {s}\n"
    out += f"추이 관계: {t}\n\n"
    
    if r and s and t:
        out += "이 관계는 동치 관계입니다.\n\n"
        out += "동치류:\n"
        classes = cls(R)
        for i, ec in enumerate(classes, 1):
            out += f"  동치류 {i}: {ec}\n"
    else:
        out += "이 관계는 동치 관계가 아닙니다.\n\n"
        
        out += "="*60 + "\n"
        out += "반사 폐포 변환\n"
        out += "="*60 + "\n"
        out += "변환 전:\n" + pm(R) + "\n"
        
        Rr = rcl(R)
        out += "변환 후:\n" + pm(Rr) + "\n"
        
        r1 = ref(Rr)
        s1 = sym(Rr)
        t1 = tra(Rr)
        out += f"반사: {r1}, 대칭: {s1}, 추이: {t1}\n"
        
        if r1 and s1 and t1:
            out += "동치 관계입니다.\n동치류:\n"
            classes = cls(Rr)
            for i, ec in enumerate(classes, 1):
                out += f"  동치류 {i}: {ec}\n"
        else:
            out += "동치 관계가 아닙니다.\n"
        
        out += "\n" + "="*60 + "\n"
        out += "대칭 폐포 변환\n"
        out += "="*60 + "\n"
        out += "변환 전:\n" + pm(R) + "\n"
        
        Rs = scl(R)
        out += "변환 후:\n" + pm(Rs) + "\n"
        
        r2 = ref(Rs)
        s2 = sym(Rs)
        t2 = tra(Rs)
        out += f"반사: {r2}, 대칭: {s2}, 추이: {t2}\n"
        
        if r2 and s2 and t2:
            out += "동치 관계입니다.\n동치류:\n"
            classes = cls(Rs)
            for i, ec in enumerate(classes, 1):
                out += f"  동치류 {i}: {ec}\n"
        else:
            out += "동치 관계가 아닙니다.\n"
        
        out += "\n" + "="*60 + "\n"
        out += "추이 폐포 변환\n"
        out += "="*60 + "\n"
        out += "변환 전:\n" + pm(R) + "\n"
        
        Rt = tcl(R)
        out += "변환 후:\n" + pm(Rt) + "\n"
        
        r3 = ref(Rt)
        s3 = sym(Rt)
        t3 = tra(Rt)
        out += f"반사: {r3}, 대칭: {s3}, 추이: {t3}\n"
        
        if r3 and s3 and t3:
            out += "동치 관계입니다.\n동치류:\n"
            classes = cls(Rt)
            for i, ec in enumerate(classes, 1):
                out += f"  동치류 {i}: {ec}\n"
        else:
            out += "동치 관계가 아닙니다.\n"
    
    txt.insert(1.0, out)

root = tk.Tk()
root.title("동치관계 판별 프로그램")
root.geometry("1200x700")

root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

left = ttk.Frame(root, padding="10")
left.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

right = ttk.Frame(root, padding="10")
right.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))

left.grid_rowconfigure(1, weight=1)
left.grid_columnconfigure(0, weight=1)
right.grid_rowconfigure(2, weight=1)
right.grid_columnconfigure(0, weight=1)

ttk.Label(left, text="분석 결과", 
         font=('Arial', 14, 'bold')).grid(row=0, column=0, pady=10, sticky=tk.W)

txt = scrolledtext.ScrolledText(left, font=('Courier', 10), wrap=tk.WORD)
txt.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

exit_btn = ttk.Button(left, text="종료", command=root.quit)
exit_btn.grid(row=2, column=0, pady=10)

ttk.Label(right, text="관계 행렬 입력 (클릭으로 0/1 토글)", 
         font=('Arial', 14, 'bold')).grid(row=0, column=0, pady=10)

mf = ttk.Frame(right)
mf.grid(row=1, column=0, pady=20)

for i in range(N):
    row = []
    for j in range(N):
        btn = tk.Button(mf, text="0", width=6, height=3,
                      bg="white", font=('Arial', 12, 'bold'),
                      command=lambda r=i, c=j: tog(r, c))
        btn.grid(row=i, column=j, padx=3, pady=3)
        row.append(btn)
    entries.append(row)

bf = ttk.Frame(right)
bf.grid(row=2, column=0, pady=20)

ttk.Button(bf, text="분석 실행", command=run, width=15).pack(pady=5)
ttk.Button(bf, text="초기화", command=clr, width=15).pack(pady=5)
ttk.Button(bf, text="단위행렬", command=idt, width=15).pack(pady=5)

root.mainloop()