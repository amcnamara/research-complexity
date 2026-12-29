import Std

/-!
A quantitative step in the masked price test. Scale rational scores and
slopes to integers. A mask is read by thresholding the absolute values
at half of their maximum. No finite indexing instance is needed for
this implication, since the formula uses only pairwise comparisons.
-/
namespace PortCharge

variable {ι : Type}

def Hits (m : ι → Bool) (u : ι → Int) : Prop :=
  (∃ j, u j ≠ 0) ∧ ∀ i, m i = true ↔ ∀ j, (u j).natAbs ≤ 2 * (u i).natAbs

theorem unique {m l : ι → Bool} {u : ι → Int} (hm : Hits m u) (hl : Hits l u) :
    m = l := by
  funext i
  have h := (hm.2 i).trans (hl.2 i).symm
  cases a : m i <;> cases b : l i <;> simp_all

def residual (m : ι → Bool) (p : ι) (u : ι → Int) (i : ι) :=
  (u i - if m i then u p else 0).natAbs

/-- A missed mask forces tangential motion, including for signed slopes. -/
theorem miss {m : ι → Bool} {p : ι} (hp : m p = true) (u : ι → Int)
    (hu : ¬ Hits m u) :
    (u p).natAbs = 0 ∨ ∃ i, i ≠ p ∧ (u p).natAbs ≤ 3 * residual m p u i := by
  apply Classical.byContradiction
  intro h
  have hn : (u p).natAbs ≠ 0 := fun he => h (.inl he)
  have bound (i : ι) : 3 * residual m p u i < (u p).natAbs := by
    by_cases hi : i = p
    · subst i
      simp [residual, hp]
      omega
    · exact Nat.lt_of_not_le (fun he => h (.inr ⟨i, hi, he⟩))
  apply hu
  refine ⟨⟨p, fun he => hn (by simp [he])⟩, fun i => ?_⟩
  constructor
  · intro hi j
    have h₁ := bound i
    have h₂ := bound j
    cases hj : m j <;> simp [residual, hi, hj] at h₁ h₂ <;> omega
  · intro h₁
    specialize h₁ p
    have h₂ := bound i
    cases hi : m i
    · simp [residual, hi] at h₂
      omega
    · rfl

theorem member_le {i : ι} {xs : List ι} (h : i ∈ xs) (f : ι → Nat) :
    f i ≤ (xs.map f).sum := by
  induction xs with
  | nil => simp at h
  | cons a t ih =>
    simp only [List.mem_cons] at h
    simp only [List.map_cons, List.sum_cons]
    rcases h with he | ht
    · subst a; omega
    · have := ih ht; omega

/-- Sum component charges even when the changes have opposite signs. -/
theorem aggregate {m : ι → Bool} {p : ι} (hp : m p = true)
    (js : List ι) (full : ∀ i, i ≠ p → i ∈ js) (us : List (ι → Int))
    (hm : ∀ u ∈ us, ¬ Hits m u) :
    ((us.map fun (u : ι → Int) => u p).sum).natAbs ≤
      3 * (us.map fun u => (js.map (residual m p u)).sum).sum := by
  induction us with
  | nil => simp
  | cons u t ih =>
    have hb := ih (fun v hv => hm v (List.mem_cons_of_mem u hv))
    have h₁ : (u p).natAbs ≤ 3 * (js.map (residual m p u)).sum := by
      rcases miss hp u (hm u (by simp)) with he | ⟨i, hi, hh⟩
      · omega
      · have := member_le (full i hi) (residual m p u)
        omega
    simp only [List.map_cons, List.sum_cons]
    have := Int.natAbs_add_le (u p) (t.map fun v => v p).sum
    omega

/-- Unit probes. U clears denominators, E is the scaled error. At the
midpoint, each affine witness is at most the approximate maximum. -/
theorem separation {x y m f g z a b e U count : Int}
    (hgap : U * count ≤ x + y - 2 * m)
    (hx : x ≤ f + e) (hy : y ≤ g + e) (hz : z ≤ m + e)
    (ha : a ≤ z) (hb : b ≤ z) (he : 8 * e ≤ U) (hc : U ≤ U * count) :
    U * count ≤ 2 * (f + g - a - b) := by omega

/-- Recenter a winner by comparing to the doubled probe. -/
theorem recenter {x y z w v err budget : Int}
    (hx : x - budget ≤ y) (hz : z ≤ x + 2 * budget)
    (hw : y ≤ w + err) (hv : v ≤ z + err) :
    x - 4 * budget - 3 * err ≤ 2 * w - v := by omega

/-- The selected missed pivot moves by at least U/2. The upper bound
comes from summing the exchanged comparisons over tangent directions.
A is the large grid step. All quantities here are nonnegative. -/
theorem incompatible {m : ι → Bool} {p : ι} (hp : m p = true)
    (js : List ι) (full : ∀ i, i ≠ p → i ∈ js) (us : List (ι → Int))
    (hm : ∀ u ∈ us, ¬ Hits m u) (A U : Nat) (hA : 0 < A) (hU : 0 < U)
    (lower : U ≤ 2 * ((us.map fun (u : ι → Int) => u p).sum).natAbs)
    (upper : 256 * (A * (us.map fun u => (js.map (residual m p u)).sum).sum)
        ≤ 17 * (A * U)) : False := by
  have h := aggregate hp js full us hm
  have h₁ := Nat.mul_le_mul_left A (Nat.le_trans lower (Nat.mul_le_mul_left 2 h))
  rw [Nat.mul_left_comm A 2, Nat.mul_left_comm A 3] at h₁
  have h₂ := Nat.mul_pos hA hU
  omega

#print axioms unique
#print axioms miss
#print axioms aggregate
#print axioms separation
#print axioms recenter
#print axioms incompatible

end PortCharge
