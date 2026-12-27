import Std

/-!
Tree cut in threshold.md. Mark a leaf iff its slot occurs more than once.
No circuit, rank estimate, grid isoperimetry or external theorem is assumed
or formalized here. The cut can even pay for an edge above the root.
-/

namespace GridExcess

inductive Tree where
  | leaf (marked : Bool)
  | fork (a b : Tree)

def leaves : Tree → Nat
  | .leaf _ => 1
  | .fork a b => leaves a + leaves b

def marks : Tree → Nat
  | .leaf m => m.toNat
  | .fork a b => marks a + marks b

/-- A two-coloring with n selected leaves, m of them marked.
    p counts edges between colors including the edge to a selected parent.
    q counts them for the very same coloring with an unselected parent. -/
inductive Cut : Tree → Nat → Nat → Nat → Nat → Prop where
  | skip (b : Bool) : Cut (.leaf b) 0 0 1 0
  | take (b : Bool) : Cut (.leaf b) 1 b.toNat 0 1
  | inside {a b n m p q n' m' p' q'} :
    Cut a n m p q → Cut b n' m' p' q' →
    Cut (.fork a b) (n + n') (m + m') (p + p') (p + p' + 1)
  | outside {a b n m p q n' m' p' q'} :
    Cut a n m p q → Cut b n' m' p' q' →
    Cut (.fork a b) (n + n') (m + m') (q + q' + 1) (q + q')

theorem blank (t : Tree) : Cut t 0 0 1 0 := by
  induction t with
  | leaf m => exact .skip m
  | fork a b ha hb => exact .outside ha hb

def Good (t : Tree) (k z : Nat) : Prop :=
  ∃ n m p q, Cut t n m p q ∧ k ≤ n ∧ n ≤ 2*k ∧ m ≤ z ∧ q ≤ 4

/- x completed regions have at least five incident edges. The y other
   completed regions have at least z+1 marks apiece. The residual cut is
   charged as if the parent were selected. -/
private def Residual (t : Tree) (k z : Nat) : Prop :=
  ∃ n m p q x y, Cut t n m p q ∧ n < k ∧
    leaves t ≤ 2*k*(x+y) + n ∧
    5*x + p ≤ 2*(x+y) ∧ (z+1)*y + m ≤ marks t

private theorem closeRegion {t : Tree} {k z n m p x y : Nat}
    (hk : 0 < k) (c : Cut t n m p (p+1)) (hn : n ≤ 2*k)
    (size : leaves t ≤ 2*k*(x+y) + n)
    (boundary : 5*x + p ≤ 2*(x+y))
    (budget : (z+1)*y + m ≤ marks t) :
    Good t k z ∨ Residual t k z := by
  by_cases small : n < k
  · exact .inr ⟨n,m,p,p+1,x,y,c,small,size,boundary,budget⟩
  by_cases many : 4 < p+1
  · right
    refine ⟨0,0,1,0,x+1,y,blank t,hk,?_,by omega,by omega⟩
    rw [show x+1+y = x+y+1 by omega, Nat.mul_succ]
    omega
  by_cases heavy : z < m
  · right
    refine ⟨0,0,1,0,x,y+1,blank t,hk,?_,by omega,?_⟩
    · rw [← Nat.add_assoc, Nat.mul_succ]
      omega
    · rw [Nat.mul_succ]
      omega
  exact .inl ⟨n,m,p,p+1,c,by omega,hn,by omega,by omega⟩

private theorem pack (t : Tree) (k z : Nat) (hk : 0 < k) :
    Good t k z ∨ Residual t k z := by
  induction t with
  | leaf m =>
    exact closeRegion (x := 0) (y := 0) hk (.take m) (by omega)
      (by simp [leaves]) (by decide) (by simp [marks])
  | fork a b ha hb =>
    rcases ha with ⟨n,m,p,q,c,lo,hi,hm,hq⟩ | ⟨n,m,p,q,x,y,c,lt,sz,bd,mg⟩
    · left
      exact ⟨_,_,_,_,.outside c (blank b),by omega,by omega,by omega,by omega⟩
    rcases hb with ⟨n',m',p',q',c',lo,hi,hm,hq⟩ |
      ⟨n',m',p',q',x',y',c',lt',sz',bd',mg'⟩
    · left
      exact ⟨_,_,_,_,.outside (blank a) c',by omega,by omega,by omega,by omega⟩
    apply closeRegion (x := x+x') (y := y+y') hk (.inside c c') (by omega)
    · rw [leaves, show x+x'+(y+y') = x+y+(x'+y') by omega, Nat.mul_add]
      omega
    · omega
    · rw [marks, Nat.mul_add]
      omega

theorem lightRegion (t : Tree) (k d h : Nat) (hk : 0 < k) (hd : 4*k ≤ d)
    (ht : d ≤ leaves t) (hm : marks t ≤ 2*h) :
    Good t k (16*k*h/d) := by
  let z := 16*k*h/d
  rcases pack t k z hk with good | ⟨n,m,p,q,x,y,_,small,sz,bd,mg⟩
  · exact good
  exfalso
  have hxy : x+y+1 ≤ 2*y := by
    by_cases hz : x+y = 0
    · rw [hz, Nat.mul_zero] at sz
      omega
    omega
  have hdy : d ≤ 4*k*y := by
    have u := Nat.mul_le_mul_left (2*k) hxy
    rw [Nat.mul_succ, ← Nat.mul_assoc, show 2*k*2 = 4*k by omega] at u
    omega
  have hy : 0 < y := by omega
  have bound : 16*k*h < (z+1)*d :=
    (Nat.div_lt_iff_lt_mul (by omega : 0 < d)).mp (Nat.lt_succ_self z)
  have contra : 16*k*h*y < 8*k*h*y := by
    calc
      _ < (z+1)*d*y := Nat.mul_lt_mul_of_pos_right bound hy
      _ = (z+1)*y*d := by ac_rfl
      _ ≤ (2*h)*(4*k*y) := Nat.mul_le_mul (by omega) hdy
      _ = 8*k*h*y := by rw [show 8 = 2*4 by decide]; ac_rfl
  exact (Nat.not_lt_of_le
    (Nat.mul_le_mul_right y (Nat.mul_le_mul_right h (Nat.mul_le_mul_right k (by decide))))) contra

#print axioms lightRegion

end GridExcess
