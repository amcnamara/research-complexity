import Std

/- Algebra of (25) and (33), using integral masses with a common
   denominator. No independence is used. Costs can be signed. -/
namespace NativeReuse
def total (u : Nat → Int) : Nat → Int
  | 0 => 0
  | i+1 => total u i + u i

def area (u : Nat → Int) := total (fun i => u (i+1))

theorem shifted (u : Nat → Int) (n : Nat) :
    total u n + u n = area u n + u 0 := by
  induction n with
  | zero => simp [area, total]
  | succ i ih =>
    unfold area at *
    simp only [total]
    omega

theorem bound (u v : Nat → Int) (n : Nat) (e : Int)
    (h : ∀ i, i < n → u i ≤ v i + e) :
    total u n ≤ total v n + (n : Int) * e := by
  induction n with
  | zero => simp [total]
  | succ i ih =>
    have a := ih (fun j hj => h j (by omega))
    have b := h i (by omega)
    have step : ((i+1 : Nat) : Int) = (i : Int)+1 := by omega
    simp only [total, step, Int.add_mul, Int.one_mul]
    omega

-- Expected rank increases on a forward link when the tests (25) fit.
theorem forward (u v : Nat → Int) (L : Nat) (m e : Int)
    (top : u 0 = m) (bottom : u L = 0)
    (cuts : ∀ i, i < L → u i ≤ v (i+1) + e) :
    area u L + m ≤ area v L + (L : Int) * e := by
  have ht := shifted u L
  have hs := bound u (fun i => v (i+1)) L e cuts
  unfold area at *
  omega

-- One restriction on the rank suffices even at error 1/N.
theorem obstruction (P Q : Nat → Nat → Int) (k : Nat) (m e : Int)
    (top : P 0 0 = m) (bottom : Q k (k+1) = 0)
    (cuts : ∀ i, i ≤ k → P i i ≤ Q i (i+1) + e)
    (link : ∀ i, i < k → Q i (i+1) ≤ P (i+1) (i+1) + e) :
    m ≤ (2*(k : Int)+1)*e := by
  have go : ∀ i, i ≤ k → m ≤ Q i (i+1) + (2*(i : Int)+1)*e := by
    intro i
    induction i with
    | zero =>
      intro _
      have b := cuts 0 (by omega)
      simp at b ⊢
      omega
    | succ j ih =>
      intro hi
      have a := ih (by omega)
      have b := link j (by omega)
      have c := cuts (j+1) hi
      have heq : 2*((j+1 : Nat) : Int)+1 = 2*(j : Int)+1+2 := by omega
      rw [heq, Int.add_mul (2*(j : Int)+1) 2 e]
      omega
  have g := go k (by omega)
  omega

-- b is the rank gain lower bound of an entire batch, e.g. q*(m-L*e).
-- P i, Q i are mean ranks at batch ends scaled by the common denominator.
theorem losses (P Q : Nat → Int) (k : Nat) (b cap : Int)
    (lo : 0 ≤ P 0) (hi : Q k ≤ cap)
    (jump : ∀ i, i ≤ k → P i + b ≤ Q i) :
    ((k : Int)+1)*b ≤ cap + total (fun i => Q i - P (i+1)) k := by
  have go : ∀ j, j ≤ k →
      ((j : Int)+1)*b ≤ Q j + total (fun i => Q i - P (i+1)) j := by
    intro j
    induction j with
    | zero =>
      intro _
      have h := jump 0 (by omega)
      simp [total]
      omega
    | succ j ih =>
      intro h
      have a := ih (by omega)
      have c := jump (j+1) h
      have step : ((j+1 : Nat) : Int) = (j : Int)+1 := by omega
      rw [total, step, Int.add_mul ((j : Int)+1) 1, Int.one_mul]
      omega
  have g := go k (by omega)
  omega

#print axioms forward
#print axioms obstruction
#print axioms losses
end NativeReuse
