import Std

/-!
Disjoint two-step grid edges in the affine expander. For an integer point (X,Y)
on the side-q torus use coordinates x = k*X mod q and y = k*Y mod q.
Divide these residues by q to get the offsets in proof.md. A horizontal unit
step changes x by k. Transpose for vertical steps.
-/

namespace LiftRegular.Grid

def Inside (q x : Int) : Prop := 100*q ≤ 1000*x ∧ 1000*x ≤ 400*q

def plus (q x y : Int) : Bool :=
  if 1000*y ≤ 155*q then decide (250*q ≤ 1000*x)
  else if 345*q ≤ 1000*y then decide (1000*x < 250*q)
  else false

def intermediate (q k x y : Int) : Int :=
  if plus q x y then x + k + 2*y else x - 2*y

private theorem narrow (q u v : Int) (lo : 0 < u-v) (hi : u-v < q) :
    u % q ≠ v % q := by
  intro eq
  have h := Int.emod_eq_of_lt (by omega : 0 ≤ u-v) hi
  rw [Int.sub_emod, eq, Int.sub_self, Int.zero_emod] at h
  omega

private theorem away (q u v : Int)
    (h : (0 < u-v ∧ u-v < q) ∨ (q < u-v ∧ u-v < 2*q)) :
    u % q ≠ v % q := by
  rcases h with ⟨lo, hi⟩ | ⟨lo, hi⟩
  · exact narrow q u v lo hi
  · have ne := narrow q u (v+q) (by omega) (by omega)
    rwa [Int.add_emod_self] at ne

/-- The intermediate point has one coordinate outside all cell squares. -/
theorem outside (q k x y w : Int) (hk : 0 < k) (small : 1000*k ≤ q)
    (hx : Inside q x) (hy : Inside q y) (hw : Inside q w) :
    intermediate q k x y % q ≠ w % q := by
  unfold Inside at *
  have far : (0 < intermediate q k x y - w ∧ intermediate q k x y - w < q) ∨
      (0 < w - intermediate q k x y ∧ w - intermediate q k x y < q) := by
    by_cases low : 1000*y ≤ 155*q
    · simp only [intermediate, plus, low, ↓reduceIte, decide_eq_true_eq]
      split <;> omega
    by_cases high : 345*q ≤ 1000*y
    · simp only [intermediate, plus, low, high, ↓reduceIte, decide_eq_true_eq]
      split <;> omega
    simp only [intermediate, plus, low, high, ↓reduceIte, Bool.false_eq_true]
    omega
  rcases far with ⟨l, h⟩ | ⟨l, h⟩
  · exact narrow q _ _ l h
  · exact Ne.symm (narrow q _ _ l h)

/-- In one row, opposite choices have distinct intermediate points, even
modulo the coarse spacing. Equal choices are translations in the full row. -/
theorem separate (q k x z y : Int) (hk : 0 < k) (small : 1000*k ≤ q)
    (hx : Inside q x) (hz : Inside q z) (hy : Inside q y)
    (p : plus q x y = true) (n : plus q z y = false) :
    intermediate q k x y % q ≠ intermediate q k z y % q := by
  unfold Inside at *
  simp only [intermediate, p, n, Bool.false_eq_true, ↓reduceIte]
  apply away
  by_cases low : 1000*y ≤ 155*q
  · simp [plus, low] at p n
    omega
  by_cases high : 345*q ≤ 1000*y
  · simp [plus, low, high] at p n
    omega
  simp [plus, low, high] at p

#print axioms outside
#print axioms separate

end LiftRegular.Grid
