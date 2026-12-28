import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Logical and mass calculations for one scheduled prefix. -/
namespace ScheduleWidth

section Bags
variable {V D : Type*}

/-- Values outside the indicated bag are irrelevant. -/
def Agrees (B : V → Prop) (a b : V → D) : Prop :=
  ∀ v, B v → a v = b v

/-- Bags are numbered parent first, with the disputed last step in bag zero.
A positive parent tuple admits a positive child tuple matching the separator. -/
theorem glue (B : ℕ → V → Prop) (good : ℕ → (V → D) → Prop)
    (n : ℕ) (root : V → D) (supported : good 0 root)
    (child : ∀ j, j < n → ∃ p, p ≤ j ∧
      (∀ i, i ≤ j → ∀ v, B (j+1) v → B i v → B p v) ∧
      (∀ a, good p a → ∃ b, good (j+1) b ∧
        ∀ v, B (j+1) v → B p v → b v = a v)) :
    ∃ f, Agrees (B 0) f root ∧
      ∀ i, i ≤ n → ∃ a, good i a ∧ Agrees (B i) f a := by
  classical
  have extend : ∀ j, j ≤ n → ∃ f, Agrees (B 0) f root ∧
      ∀ i, i ≤ j → ∃ a, good i a ∧ Agrees (B i) f a := by
    intro j
    induction j with
    | zero =>
      intro _
      refine ⟨root, fun _ _ => rfl, ?_⟩
      intro i hi
      have eq := Nat.eq_zero_of_le_zero hi
      subst i
      exact ⟨root, supported, fun _ _ => rfl⟩
    | succ j ih =>
      intro hj
      obtain ⟨f, hr, hold⟩ := ih (Nat.le_of_succ_le hj)
      obtain ⟨p, hp, cover, lift⟩ := child j hj
      obtain ⟨a, ha, hfa⟩ := hold p hp
      obtain ⟨b, hb, same⟩ := lift a ha
      let g := fun v => if B (j+1) v then b v else f v
      have keep : ∀ i, i ≤ j → Agrees (B i) g f := by
        intro i hi v hv
        by_cases h : B (j+1) v
        · have vp := cover i hi v h hv
          exact (if_pos h).trans ((same v h vp).trans (hfa v vp).symm)
        · exact if_neg h
      refine ⟨g, fun v h => (keep 0 (Nat.zero_le j) v h).trans (hr v h), ?_⟩
      intro i hi
      rcases Nat.eq_or_lt_of_le hi with eq | lt
      · subst i
        exact ⟨b, hb, fun _ h => if_pos h⟩
      · have ij := Nat.le_of_lt_succ lt
        obtain ⟨u, hu, hfu⟩ := hold i ij
        exact ⟨u, hu, fun v h => (keep i ij v h).trans (hfu v h)⟩
  exact extend n le_rfl

end Bags

open Finset

/-- For one fixed exterior event, the flag masses refer to consecutive record
boundaries on its active part. No joint law on all records is assumed. -/
theorem selectMass (n : ℕ) (flag pick : ℕ → ℝ) (idle total : ℝ)
    (start : flag 0 = 0)
    (step : ∀ i, i < n → flag i + pick i = flag (i+1))
    (complete : idle + flag n = total) :
    idle + ∑ i ∈ range n, pick i = total := by
  have telescope : ∀ j, j ≤ n → ∑ i ∈ range j, pick i = flag j := by
    intro j
    induction j with
    | zero => intro _; simpa using start.symm
    | succ j ih =>
      intro hj
      rw [sum_range_succ, ih (Nat.le_of_succ_le hj), step j hj]
  rw [telescope n le_rfl, complete]

/-- A first-column edge has weak rise one after adding s at a wrap.
Transport and the corner count make every supported rise exact. -/
theorem noSlack {I : Type*} [Fintype I] (w u v wrap : I → ℝ) (s : ℝ)
    (nonneg : ∀ i, 0 ≤ w i)
    (rise : ∀ i, u i + 1 ≤ v i + s * wrap i)
    (transport : ∑ i, w i * v i = ∑ i, w i * u i)
    (mass : ∑ i, w i = s) (corner : ∑ i, w i * wrap i = 1)
    (i : I) (positive : 0 < w i) :
    v i + s * wrap i = u i + 1 := by
  let d := fun j => w j * ((v j + s * wrap j) - (u j + 1))
  have nn : ∀ j, 0 ≤ d j :=
    fun j => mul_nonneg (nonneg j) (sub_nonneg.mpr (rise j))
  have zero : ∑ j, d j = 0 := by
    dsimp only [d]
    simp_rw [mul_sub, mul_add, mul_one, mul_left_comm (w _) s]
    rw [sum_sub_distrib, sum_add_distrib, sum_add_distrib, ← mul_sum,
        transport, corner, mass, mul_one, sub_self]
  have bound : d i ≤ ∑ j, d j :=
    single_le_sum (f := d) (fun j _ => nn j) (mem_univ i)
  rw [zero] at bound
  exact sub_eq_zero.mp ((mul_eq_zero.mp
    (show w i * ((v i + s * wrap i) - (u i + 1)) = 0 from
      le_antisymm bound (nn i))).resolve_left positive.ne')

#print axioms glue
#print axioms selectMass
#print axioms noSlack
end ScheduleWidth
