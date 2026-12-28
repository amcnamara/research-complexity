import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace LocalPruning
open Finset

/-- After a local word rewrite, the old middle label partitions the
events going to a fixed new vector. The loss is added once per charge. -/
theorem transport {A B : Type} [Fintype A] [Fintype B] [DecidableEq B]
    (f : A → B) (p retained loss : A → ℝ) (q : B → ℝ)
    (extension : ∀ i, p i ≤ retained i + loss i)
    (recover : ∀ j, (∑ i, if f i = j then retained i else 0) ≤ q j) :
    ∑ i, p i ≤ (∑ j, q j) + ∑ i, loss i := by
  have h : ∑ i, retained i ≤ ∑ j, q j := by
    calc
      ∑ i, retained i = ∑ j, ∑ i, if f i = j then retained i else 0 := by
        rw [sum_comm]
        simp
      _ ≤ ∑ j, q j := sum_le_sum (fun j _ => recover j)
  calc
    ∑ i, p i ≤ ∑ i, (retained i + loss i) := sum_le_sum (fun i _ => extension i)
    _ = (∑ i, retained i) + ∑ i, loss i := sum_add_distrib
    _ ≤ _ := add_le_add h le_rfl

/-- One arbitrary event within the retained parent support. Applying
this to its relative complement proves the two-sided bound too. -/
theorem normalized (a b u v ε : ℝ) (ha : 0 < a) (ha' : a ≤ 1)
    (hb : 0 < b) (hb' : b ≤ 1) (hu : 0 ≤ u) (hv : v ≤ b)
    (hd : v ≤ u + ε) :
    v / b - u / a ≤ ε + (1-b) := by
  have hp : u ≤ u / a := (le_div_iff₀ ha).mpr (by nlinarith)
  have hc : v / b ≤ v + (1-b) := (div_le_iff₀ hb).mpr (by nlinarith)
  linarith

/-- Two selected walks of the same offset end at the same owner. Equal
slots then identify the terminal vertex. Only finitely many records exist. -/
theorem growth {V W X Y : Type} [Fintype X] [Fintype Y]
    (s : Finset V) (owner : V → W) (offset : V → X) (slot : V → Y)
    (same : ∀ u ∈ s, ∀ v ∈ s, offset u = offset v → owner u = owner v)
    (unique : ∀ u ∈ s, ∀ v ∈ s, owner u = owner v → slot u = slot v → u = v) :
    s.card ≤ Fintype.card X * Fintype.card Y := by
  classical
  let key := fun u => (offset u, slot u)
  have inj : Set.InjOn key (s : Set V) := by
    intro u hu v hv eq
    exact unique u hu v hv (same u hu v hv (congrArg Prod.fst eq)) (congrArg Prod.snd eq)
  calc
    s.card = (s.image key).card := (card_image_of_injOn inj).symm
    _ ≤ Fintype.card (X × Y) := card_le_univ _
    _ = _ := Fintype.card_prod X Y

/-- If every successive shell were large, the volume bound would fail. -/
theorem layer (v : ℕ → ℝ) (r : ℕ) (η : ℝ) (hη : 0 ≤ η)
    (h0 : v 0 = 1) (hr : v r < (1 + η)^r) :
    ∃ i < r, v (i+1) - v i ≤ η * v i := by
  by_contra h
  have hstep : ∀ i < r, (1 + η) * v i ≤ v (i+1) := by
    intro i hi
    have hn : ¬v (i+1) - v i ≤ η * v i := fun hh => h ⟨i, hi, hh⟩
    linarith
  have hpow : ∀ i ≤ r, (1 + η)^i ≤ v i := by
    intro i
    induction i with
    | zero => simp [h0]
    | succ i ih =>
      intro hi
      rw [pow_succ']
      exact (mul_le_mul_of_nonneg_left (ih (Nat.le_of_succ_le hi))
        (by linarith)).trans (hstep i hi)
  exact (not_le_of_gt hr) (hpow r le_rfl)

#print axioms transport
#print axioms normalized
#print axioms growth
#print axioms layer
end LocalPruning
