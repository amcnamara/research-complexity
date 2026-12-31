import Mathlib.LinearAlgebra.Finsupp.LinearCombination
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic

namespace RegisterRestriction
open Finset

variable {A I : Type*}

/-- A row on which many members agree. The candidate rows may depend
on the current set of parameters. Each parameter has at most z defects. -/
theorem thinOnce (S : Finset A) (I₀ : Finset I) (ok : A → I → Prop)
    [∀ a i, Decidable (ok a i)] (z b : ℕ)
    (hz : z < b) (many : b ≤ I₀.card)
    (cost : ∀ a ∈ S, (I₀.filter fun i => ¬ok a i).card ≤ z) :
    ∃ i ∈ I₀, (b-z) * S.card ≤ b * (S.filter fun a => ok a i).card := by
  classical
  have rowSum :
      ∑ i ∈ I₀, (S.filter fun a => ¬ok a i).card ≤ S.card * z := by
    have count (i : I) : (S.filter fun a => ¬ok a i).card =
        ∑ a ∈ S, if ¬ok a i then 1 else 0 := by simp only [sum_boole, Nat.cast_id]
    simp_rw [count]
    rw [sum_comm]
    calc
      _ ≤ ∑ _a ∈ S, z := by
        refine sum_le_sum fun a ha => ?_
        simpa only [sum_boole, Nat.cast_id] using cost a ha
      _ = _ := by rw [sum_const, nsmul_eq_mul, Nat.cast_id]
  obtain ⟨i, hi, h⟩ : ∃ i ∈ I₀, b * (S.filter fun a => ¬ok a i).card ≤ S.card * z := by
    apply Classical.byContradiction
    intro he
    have no : ∀ i ∈ I₀, S.card * z < b * (S.filter fun a => ¬ok a i).card :=
      fun i hi => not_le.mp (fun h => he ⟨i, hi, h⟩)
    have big := sum_lt_sum_of_nonempty (card_pos.mp (lt_of_lt_of_le (Nat.zero_lt_of_lt hz) many)) no
    rw [sum_const, nsmul_eq_mul, Nat.cast_id, ← mul_sum] at big
    exact (not_lt.mpr ((Nat.mul_le_mul_left b rowSum).trans
      (Nat.mul_le_mul_right _ many))) big
  refine ⟨i, hi, ?_⟩
  have eqn := filter_card_add_filter_neg_card_eq_card (s := S) (fun a => ok a i)
  have eq' : b * (S.filter fun a => ok a i).card +
      b * (S.filter fun a => ¬ok a i).card = b * S.card := by
    rw [← mul_add, eqn]
  rw [Nat.sub_mul, mul_comm z]
  omega

/-- At most q successful thinnings until the state has small cardinality.
The projective rank argument supplies the integer potential and active rows. -/
theorem thinMany (S : Finset A) (rows : Finset A → Finset I)
    (ok : A → I → Prop) [∀ a i, Decidable (ok a i)]
    (pot : Finset A → ℕ) (z b cap : ℕ) (hz : z < b)
    (active : ∀ T ⊆ S, cap < T.card → b ≤ (rows T).card)
    (cost : ∀ T ⊆ S, ∀ a ∈ T, ((rows T).filter fun i => ¬ok a i).card ≤ z)
    (drop : ∀ T ⊆ S, cap < T.card → ∀ i ∈ rows T,
      pot (T.filter fun a => ok a i) < pot T)
    (q : ℕ) (start : pot S ≤ q) :
    (b-z)^q * S.card ≤ b^q * cap := by
  suffices aux : ∀ n, ∀ T ⊆ S, pot T ≤ n → (b-z)^n * T.card ≤ b^n * cap by
    exact aux q S (Subset.refl S) start
  intro n
  induction n with
  | zero =>
    intro T t hn
    by_cases small : T.card ≤ cap
    · simpa using small
    obtain ⟨i, hi, _⟩ := thinOnce T (rows T) ok z b hz (active T t (not_le.mp small)) (cost T t)
    have := drop T t (not_le.mp small) i hi
    omega
  | succ n ih =>
    intro T t hn
    by_cases small : T.card ≤ cap
    · exact Nat.mul_le_mul (Nat.pow_le_pow_left (Nat.sub_le b z) _) small
    obtain ⟨i, hi, keep⟩ := thinOnce T (rows T) ok z b hz (active T t (not_le.mp small)) (cost T t)
    have d := drop T t (not_le.mp small) i hi
    have step := ih (T.filter fun a => ok a i) (Subset.trans (filter_subset _ _) t) (by omega)
    calc
      _ = (b-z)^n * ((b-z) * T.card) := by rw [pow_succ, mul_assoc]
      _ ≤ (b-z)^n * (b * (T.filter fun a => ok a i).card) := Nat.mul_le_mul_left _ keep
      _ = b * ((b-z)^n * (T.filter fun a => ok a i).card) := by ring
      _ ≤ b * (b^n * cap) := Nat.mul_le_mul_left b step
      _ = b^(n+1) * cap := by ring

#print axioms thinOnce
#print axioms thinMany

/-- If neither span changes, the selected equation already holds at
each discarded weight, contradicting the choice of an active row.
I indexes old exact rows and A the retained weights. -/
theorem forced [Fintype A] [Fintype I] {V W Y : Type*}
    [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
    [AddCommGroup Y] [Module ℝ Y]
    (x : A → V) (v : V) (w : I → W) (u : W)
    (f : I → V →ₗ[ℝ] Y) (g : V →ₗ[ℝ] Y)
    (z : A → W →ₗ[ℝ] Y) (t : W →ₗ[ℝ] Y)
    (h₁ : ∀ i, f i v = t (w i)) (h₂ : ∀ a i, f i (x a) = z a (w i))
    (h₃ : ∀ a, g (x a) = z a u)
    (hv : v ∈ Submodule.span ℝ (Set.range x))
    (hu : u ∈ Submodule.span ℝ (Set.range w)) :
    g v = t u := by
  obtain ⟨c, hc⟩ := (Submodule.mem_span_range_iff_exists_fun ℝ).mp hv
  obtain ⟨d, hd⟩ := (Submodule.mem_span_range_iff_exists_fun ℝ).mp hu
  calc
    g v = ∑ a, c a • z a u := by rw [← hc, map_sum]; simp_rw [map_smul, h₃]
    _ = ∑ a, ∑ i, c a • d i • f i (x a) := by
      rw [← hd]
      simp_rw [map_sum, map_smul, h₂, Finset.smul_sum]
    _ = ∑ i, d i • f i v := by
      rw [sum_comm, ← hc]
      simp_rw [map_sum, map_smul, Finset.smul_sum]
      refine sum_congr rfl fun i _ => sum_congr rfl fun a _ => ?_
      exact smul_comm _ _ _
    _ = t u := by rw [← hd, map_sum]; simp_rw [map_smul, h₁]

#print axioms forced

end RegisterRestriction
