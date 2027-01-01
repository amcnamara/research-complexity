import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

/-! One base in outer.md. Horizontal points are represented by their readings
on the nonbase facet normals. Support at a positive height is an input. -/
namespace OuterBase

variable {I X : Type*}

/-- Height in the translated polar is measured above the base.
The bound already includes the constant shift of the origin. -/
def slice (s bound y : I → ℝ) (h : ℝ) : Prop :=
  0 ≤ h ∧ ∀ i, y i + s i * h ≤ bound i

theorem lower {s bound q : I → ℝ} {h t : ℝ}
    (hs : ∀ i, 0 ≤ s i) (hq : slice s bound q h)
    (ht : 0 ≤ t) (hle : t ≤ h) : slice s bound q t := by
  refine ⟨ht, fun i => ?_⟩
  exact le_trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left hle (hs i))) (hq.2 i)

/-- Every word can be added even at a nonmaximizing point of the section. -/
theorem includeAll {s bound q : I → ℝ} (p : X → I → ℝ) {h : ℝ}
    (safe : ∀ x i, p x i ≤ s i) (hq : slice s bound q h) (x : X) :
    slice s bound (fun i => q i + h * p x i) 0 := by
  refine ⟨le_rfl, fun i => ?_⟩
  simp only [mul_zero, add_zero]
  rw [mul_comm]
  exact le_trans (add_le_add le_rfl (mul_le_mul_of_nonneg_right (safe x i) hq.1)) (hq.2 i)

/-- A supporting point upstairs and all its downward translates have the
same horizontal reading. This gives equality of the two slice optima. -/
theorem equalMax {s bound z : I → ℝ} (u : (I → ℝ) → ℝ) {h δ : ℝ}
    (A : Set (I → ℝ)) (ha : z ∈ A)
    (hs : ∀ i, 0 ≤ s i) (hz : slice s bound z h)
    (hm : ∀ y ∈ A, ∀ t, slice s bound y t → u y ≤ u z)
    (hd : 0 < δ) (hle : δ ≤ h) :
    ∀ t ∈ ({0, δ} : Set ℝ), z ∈ A ∧ slice s bound z t ∧
      ∀ y ∈ A, slice s bound y t → u y ≤ u z := by
  intro t ht
  refine ⟨ha, ?_, fun y hy hf => hm y hy t hf⟩
  rcases ht with rfl | ht
  · exact lower hs hz le_rfl (hd.le.trans hle)
  · rw [Set.mem_singleton_iff] at ht
    exact ht.symm ▸ lower hs hz hd.le hle

/-- One common height works for any number of tests with positive
witnesses selected from a nonempty finite list. -/
theorem uniform {U : Type*} {H : Finset ℝ} (hne : H.Nonempty)
    (hp : ∀ h ∈ H, 0 < h) (P : U → ℝ → Prop)
    (w : ∀ u, ∃ h ∈ H, P u h) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ u, ∃ h, δ ≤ h ∧ P u h := by
  refine ⟨H.min' hne, hp _ (H.min'_mem hne), fun u => ?_⟩
  obtain ⟨h, hh, hP⟩ := w u
  exact ⟨h, H.min'_le _ hh, hP⟩

/-- Vanishing at a base facet, together with the translated copy of every
word below an incident positive point, forces the height inequality. -/
theorem force {q p s c h : ℝ} (onFace : q + s * h = c)
    (summed : q + h * p ≤ c) (pos : 0 < h) : p ≤ s := by
  exact le_of_mul_le_mul_left (by linarith) pos

/-- Coding the first bit where a lifted vertex leaves the forbidden list.
At each nonempty prefix before that bit, any one extending forbidden word
and the bit index determine a whole subcube free of that list. -/
theorem firstExit {n : ℕ} (a : Fin n → Bool) (bad : Set (Fin n → Bool))
    (hn : bad.Nonempty) (ha : a ∉ bad) :
    ∃ b ∈ bad, ∃ i : Fin n, (∀ j < i, a j = b j) ∧ a i ≠ b i ∧
      ∀ c ∈ bad, (∀ j < i, c j = b j) → c i = b i := by
  classical
  -- More directly take the first length with no extension, including n.
  let U := (Finset.range (n+1)).filter
    (fun k => ¬∃ c ∈ bad, ∀ j : Fin n, j.val < k → c j = a j)
  have mem : n ∈ U := by
    refine Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (Nat.lt_succ_self _), ?_⟩
    rintro ⟨c, hc, h⟩
    exact ha ((funext fun j => h j j.isLt : c = a) ▸ hc)
  have ne : U.Nonempty := ⟨n, mem⟩
  let m := U.min' ne
  have hm := (Finset.mem_filter.mp (show m ∈ U from U.min'_mem ne)).2
  have mpos : 0 < m := by
    by_contra h
    obtain ⟨c, hc⟩ := hn
    exact hm ⟨c, hc, fun j hj => (h (Nat.zero_le _ |>.trans_lt hj)).elim⟩
  have mle : m ≤ n := U.min'_le _ mem
  let i : Fin n := ⟨m-1, by omega⟩
  have prior : ∃ c ∈ bad, ∀ j : Fin n, j.val < i.val → c j = a j := by
    by_contra h
    have hi : i.val ∈ U := Finset.mem_filter.mpr
      ⟨Finset.mem_range.mpr (by omega), h⟩
    have := show m ≤ i.val from U.min'_le _ hi
    dsimp [i] at this
    omega
  obtain ⟨b, hb, he⟩ := prior
  have none : ∀ c ∈ bad, (∀ j < i, c j = b j) → c i ≠ a i := by
    intro c hc hp
    refine fun h => hm ⟨c, hc, fun j hj => ?_⟩
    by_cases hj' : j < i
    · exact (hp j hj').trans (he j hj')
    · have eq : j = i := by
        apply Fin.ext
        change ¬j.val < m - 1 at hj'
        change j.val = m - 1
        omega
      exact eq.symm ▸ h
  have diff := none b hb (fun _ _ => rfl)
  refine ⟨b, hb, i, fun j hj => (he j hj).symm, Ne.symm diff, fun c hc hp => ?_⟩
  have diff' := none c hc hp
  cases hai : a i <;> cases hbi : b i <;> cases hci : c i <;> simp_all

#print axioms lower
#print axioms includeAll
#print axioms equalMax
#print axioms uniform
#print axioms force
#print axioms firstExit
end OuterBase
