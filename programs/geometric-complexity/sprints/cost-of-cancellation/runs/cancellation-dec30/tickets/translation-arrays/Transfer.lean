import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Algebra of the common-column transfer and the certificate on the
membership box. The circuit, its size and the rank lower bound (20) are
external. Inputs may use the same wire repeatedly. -/
namespace TranslationArrays

open Finset

/-- Per edge of (5), after removing the common coefficient X. -/
theorem edge (a b x y v : ℝ) (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1) :
    (a - b) * y * (v - x) =
      (a - b) * (1 + y*v - 3*b) -
        ((1-b) * (1+y*x) + b * (2-y*x)) * |a-b| := by
  rcases ha with h | h <;> rcases hb with k | k <;>
    rw [h, k] <;> simp <;> ring

variable {I J : Type} [Fintype I] [Fintype J]

/-- Positive mixing in (5) makes the support independent of the query. -/
theorem mix_support (w g : I → ℝ) (hw : ∀ i, 0 < w i) (hg : ∀ i, 0 ≤ g i) :
    0 < ∑ i, w i * g i ↔ ∃ i, 0 < g i := by
  constructor
  · intro h
    by_contra bad
    have z : ∀ i, g i = 0 :=
      fun i => le_antisymm (le_of_not_gt fun p => bad ⟨i, p⟩) (hg i)
    simp [z] at h
  · rintro ⟨i, hi⟩
    exact lt_of_lt_of_le (mul_pos (hw i) hi)
      (single_le_sum (f := fun i => w i * g i)
        (fun j _ => mul_nonneg (hw j).le (hg j)) (mem_univ i))

/-- Identity and positivity of both products on one orientation of (12). -/
theorem oriented (U V f g : ℝ) (hf : |f| ≤ U) (hg : |g| ≤ V) :
    0 ≤ U+f ∧ 0 ≤ U-f ∧ 0 ≤ V+g ∧ 0 ≤ V-g ∧
    U*V+f*g = ((U+f)*(V+g)+(U-f)*(V-g))/2 := by
  rw [abs_le] at hf hg
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · linarith
  · linarith
  · linarith
  · linarith
  · ring

/-- Gate residual (13), with s the number of disagreeing input slots.
For a deterministic gate every output disagreement is bounded by s. -/
theorem gate (s : ℝ) (charge diff : I → ℝ)
    (nonneg : ∀ i, 0 ≤ charge i) (bound : ∀ i, diff i ≤ s) :
    0 ≤ (∑ i, charge i) * s - ∑ i, charge i * diff i := by
  rw [sum_mul]
  exact sub_nonneg.mpr (sum_le_sum fun i _ =>
    mul_le_mul_of_nonneg_left (bound i) (nonneg i))

/-- Each output use of a shared wire adds demand, charged only once at
its producer. After cancellation only the raw-input disagreement remains.
I indexes wires and J indexes gates. The matrices give charges arriving
at a gate from its outputs and passed back to its inputs respectively. -/
theorem telescope (raw leaf diff term : I → ℝ) (out inp : J → I → ℝ)
    (balance : ∀ i, raw i + ∑ j, out j i = leaf i + ∑ j, inp j i)
    (leaf_ok : ∀ i, 0 ≤ term i + leaf i * diff i)
    (gate_ok : ∀ j, 0 ≤ ∑ i, (inp j i - out j i) * diff i) :
    (∑ i, (term i + raw i * diff i)) =
      (∑ i, (term i + leaf i * diff i)) +
        ∑ j, ∑ i, (inp j i - out j i) * diff i ∧
    0 ≤ ∑ i, (term i + raw i * diff i) := by
  have h : (∑ i, (term i + raw i * diff i)) =
      (∑ i, (term i + leaf i * diff i)) +
        ∑ j, ∑ i, (inp j i - out j i) * diff i := by
    rw [sum_comm (f := fun j i => (inp j i - out j i) * diff i),
        ← sum_add_distrib]
    refine sum_congr rfl (fun i _ => ?_)
    rw [← sum_mul, sum_sub_distrib]
    have c := congrArg (fun a : ℝ => a * diff i) (balance i)
    dsimp only at c
    linarith
  exact ⟨h, h.symm ▸ add_nonneg (sum_nonneg fun i _ => leaf_ok i)
    (sum_nonneg fun j _ => gate_ok j)⟩


/-- The common vector (20a). The same choice of lifts up and um is
tested against every f. The index i stands for a selector/right pair. -/
noncomputable def mixed (y : I → ℝ) (up um : I → J → ℝ) (j : J) : ℝ :=
  ∑ i, ((1+y i/2)*up i j + (1-y i/2)*um i j)

omit [Fintype J] in
theorem mixed_support (y : I → ℝ) (up um : I → J → ℝ)
    (hy : ∀ i, |y i| ≤ 1)
    (hp : ∀ i j, 0 ≤ up i j) (hm : ∀ i j, 0 ≤ um i j) (j : J) :
    0 ≤ mixed y up um j ∧
    (0 < mixed y up um j ↔ ∃ i, 0 < up i j ∨ 0 < um i j) := by
  have a (i : I) : 0 < 1+y i/2 := by
    have h := (abs_le.mp (hy i)).1
    linarith
  have b (i : I) : 0 < 1-y i/2 := by
    have h := (abs_le.mp (hy i)).2
    linarith
  have c (i : I) : 0 ≤ (1+y i/2)*up i j + (1-y i/2)*um i j :=
    add_nonneg (mul_nonneg (a i).le (hp i j)) (mul_nonneg (b i).le (hm i j))
  refine ⟨sum_nonneg fun i _ => c i, ?_, ?_⟩
  · intro h
    by_contra bad
    have p (i : I) : up i j = 0 :=
      le_antisymm (le_of_not_gt fun z => bad ⟨i, Or.inl z⟩) (hp i j)
    have m (i : I) : um i j = 0 :=
      le_antisymm (le_of_not_gt fun z => bad ⟨i, Or.inr z⟩) (hm i j)
    simp [mixed, p, m] at h
  · rintro ⟨i, hi⟩
    apply lt_of_lt_of_le _ (single_le_sum
      (f := fun k => (1+y k/2)*up k j + (1-y k/2)*um k j)
      (fun k _ => c k) (mem_univ i))
    rcases hi with h | h
    · exact add_pos_of_pos_of_nonneg (mul_pos (a i) h) (mul_nonneg (b i).le (hm i j))
    · exact add_pos_of_nonneg_of_pos (mul_nonneg (a i).le (hp i j)) (mul_pos (b i) h)

theorem mixed_value (y z : I → ℝ) (up um : I → J → ℝ) (f : J → ℝ) (e : ℝ)
    (hp : ∀ i, ∑ j, f j * up i j = e + z i)
    (hm : ∀ i, ∑ j, f j * um i j = e - z i) :
    ∑ j, f j * mixed y up um j =
      2 * (Fintype.card I : ℝ) * e + ∑ i, z i * y i := by
  unfold mixed
  simp only [mul_sum]
  rw [sum_comm]
  have h (i : I) :
      (∑ j, f j * ((1+y i/2)*up i j + (1-y i/2)*um i j)) = 2*e + z i*y i := by
    calc
      _ = (1+y i/2)*(∑ j, f j * up i j) + (1-y i/2)*(∑ j, f j * um i j) := by
          rw [mul_sum, mul_sum, ← sum_add_distrib]
          exact sum_congr rfl fun j _ => by ring
      _ = _ := by rw [hp, hm]; ring
  simp_rw [h]
  rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul]
  ring

/-- The fractional-label correction (21a), divided by the row sum. -/
theorem fractional (a b t l : ℝ) (ha : a = 0 ∨ a = 1) (hb : 0 ≤ b) (hb' : b ≤ 1) :
    (1-a)*b*(l+t) + a*(1-b)*(l-t) = l*|a-b| - (a-b)*t := by
  rcases ha with h | h
  · rw [h, abs_of_nonpos (show 0-b ≤ 0 by linarith)]
    ring
  · rw [h, abs_of_nonneg (show 0 ≤ 1-b by linarith)]
    ring

#print axioms mixed_support
#print axioms mixed_value
#print axioms fractional

#print axioms edge
#print axioms mix_support
#print axioms oriented
#print axioms gate
#print axioms telescope

end TranslationArrays
