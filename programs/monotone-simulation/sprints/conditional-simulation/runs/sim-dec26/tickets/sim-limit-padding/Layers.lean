import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Tactic.Linarith

/-! Finite lemmas for transferring agreement on selected Hamming layers.
The arithmetic hypotheses below count the parts, prescribed edges and spare edges.
No circuit lower bound or asymptotic estimate is assumed by the clique lemma. -/
namespace LayerTransfer

/-- Extra vertices get label none. They are independent and avoid two named parts.
Every row of a clique of the prescribed order is an original vertex.
Reindexing the rows gives one vertex from each part. -/
theorem forcedParts {k : ℕ} {V : Type*} (part : V → Option (Fin k))
    (a b : Fin k) (ab : a ≠ b) (E : V → V → Prop)
    (proper : ∀ x y, E x y → part x ≠ part y)
    (miss : ∀ x y, E x y → part x = none → part y ≠ some a ∧ part y ≠ some b)
    (c : Fin k → V) (hc : ∀ i j, i ≠ j → E (c i) (c j)) :
    ∃ p : Equiv.Perm (Fin k), ∀ i, part (c (p i)) = some i := by
  let label := fun i => (part (c i)).getD a
  have inj : Function.Injective label := by
    intro i j h
    by_contra ij
    have hn := proper _ _ (hc i j ij)
    have hl := miss _ _ (hc i j ij)
    have hr := miss _ _ (hc j i (Ne.symm ij))
    cases hi : part (c i) <;> cases hj : part (c j)
    · exact hn (hi.trans hj.symm)
    · have ha := (hl hi).1
      simp [label, hi, hj] at h
      exact ha (by rw [hj, h])
    · have ha := (hr hj).1
      simp [label, hi, hj] at h
      exact ha (by rw [hi, h])
    · simp [label, hi, hj] at h
      exact hn (by rw [hi, hj, h])
  let e := Equiv.ofBijective label ((Fintype.bijective_iff_injective_and_card label).mpr
    ⟨inj, rfl⟩)
  have val (i) : label (e.symm i) = i := e.apply_symm_apply i
  have hb : part (c (e.symm b)) = some b := by
    have eq := val b
    cases he : part (c (e.symm b)) <;> simp [label, he] at eq
    · exact (ab eq).elim
    · rw [eq]
  refine ⟨e.symm, fun i => ?_⟩
  have eq := val i
  cases hi : part (c (e.symm i)) with
  | none =>
    have hne : e.symm i ≠ e.symm b := by
      intro h
      rw [h, hb] at hi
      contradiction
    exact ((miss _ _ (hc _ _ hne) hi).2 hb).elim
  | some t =>
    simp [label, hi] at eq
    rw [eq]

/-- N is the number of edges. B is the number already fixed high,
r the number of distinct data edges, p the number of original parts and
e their excess vertex count. F counts a subset of the freely settable edges. -/
theorem spareEdges (v k N p e r B F : ℕ)
    (hv : 256 ≤ v) (hk : v ≤ 2*k) (hk' : 2*k ≤ v+1)
    (hN : 2*N+v = v*v) (hp : 64*p ≤ v) (he : 64*e ≤ v) (hr : 64*r ≤ v)
    (low : (k-p)*(k-p-1) ≤ 2*B)
    (high : 2*B ≤ (k+e)*(k+e))
    (free : (v-k-e)*(k-2) ≤ F) :
    3*(B+r) ≤ N ∧ 2*N ≤ 3*(B+F) := by
  have h₁ := Nat.mul_le_mul (show 25*(k+e) ≤ 13*v by omega)
    (show 25*(k+e) ≤ 13*v by omega)
  have h₂ := Nat.mul_le_mul (show 12*v ≤ 25*(k-p) by omega)
    (show 12*v ≤ 25*(k-p-1) by omega)
  have h₃ := Nat.mul_le_mul (show 12*v ≤ 25*(v-k-e) by omega)
    (show 12*v ≤ 25*(k-2) by omega)
  have h₄ := Nat.mul_le_mul_right v hv
  constructor
  · nlinarith only [hN, hr, high, h₁, h₄]
  · nlinarith only [hN, low, free, h₂, h₃]

/-- The number of spare ones at each requested layer is nondecreasing.
Thus a positive unary counter suffices for all the gaps at once. -/
theorem offsets (a : ℕ → ℕ) (d l r B F : ℕ)
    (step : ∀ i, i+1 < d → a i < a (i+1))
    (bounds : ∀ i, i < d → B+r ≤ a i ∧ a i ≤ B+F)
    (fits : l+d ≤ r+1) :
    ∃ t : ℕ → ℕ, (∀ i, i < d → t i ≤ F ∧ B+(l+i)+t i = a i) ∧
      (∀ i j, i ≤ j → j < d → t i ≤ t j) := by
  refine ⟨fun i => a i - (B+(l+i)), ?_, ?_⟩
  · intro i hi
    have := bounds i hi
    dsimp
    omega
  · intro i j hij hj
    dsimp
    induction j, hij using Nat.le_induction with
    | base => exact le_rfl
    | succ j _ ih =>
      have h := step j hj
      exact le_trans (ih (by omega)) (by omega)

#print axioms forcedParts
#print axioms spareEdges
#print axioms offsets

end LayerTransfer
