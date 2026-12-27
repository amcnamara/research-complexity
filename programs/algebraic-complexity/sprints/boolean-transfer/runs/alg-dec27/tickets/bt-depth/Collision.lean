import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Ring

/-!
Two counting steps for (1) of depth.md. The first theorem sums over ordered
samples without replacement in a fixed partition. The second combines possibly
different partitions on one finite sample space. No probabilistic independence
between summands is assumed. The arithmetic formula, its restrictions, the
probability of killing wide factors and the base rank bound are external.
-/

namespace PlantedDepth

variable {A B : Type*} [DecidableEq A] [DecidableEq B]

/-- Partition labels already seen double the weight. -/
def step (f : A → B) (seen : Finset B) (x : A) : ℕ :=
  1 + if f x ∈ seen then 1 else 0

/-- Sum of products of step weights over all ordered samples of length t.
Erase each draw, then remember its label. -/
def mass (f : A → B) (pool : Finset A) (seen : Finset B) : ℕ → ℕ
  | 0 => 1
  | t + 1 => ∑ x ∈ pool, step f seen x * mass f (pool.erase x) (insert (f x) seen) t

/-- Numerator of the sequential moment bound when i draws have been made.
Its denominator is the number of completions, the same product at w = 0. -/
def cap (N w i : ℕ) : ℕ → ℕ
  | 0 => 1
  | t + 1 => (N - i + i * w) * cap N w (i + 1) t

theorem step_sum (f : A → B) (pool : Finset A) (seen : Finset B)
    {i w : ℕ} (hseen : seen.card ≤ i)
    (hwidth : ∀ b, (pool.filter fun x => f x = b).card ≤ w) :
    ∑ x ∈ pool, step f seen x ≤ pool.card + i * w := by
  have cover : (pool.filter fun x => f x ∈ seen) ⊆
      seen.biUnion (fun b => pool.filter fun x => f x = b) := by
    intro x hx
    obtain ⟨hin, hb⟩ := Finset.mem_filter.mp hx
    exact Finset.mem_biUnion.mpr ⟨f x, hb, Finset.mem_filter.mpr ⟨hin, rfl⟩⟩
  unfold step
  rw [Finset.sum_add_distrib, ← Finset.card_filter, Finset.sum_const, nsmul_eq_mul, Nat.cast_id, mul_one]
  apply Nat.add_le_add_left
  exact (Finset.card_le_card cover).trans
    ((Finset.card_biUnion_le_card_mul _ _ w (fun b _ => hwidth b)).trans
      (Nat.mul_le_mul_right w hseen))

theorem mass_le_cap (f : A → B) (pool : Finset A) (seen : Finset B)
    (N w i t : ℕ) (hpool : pool.card = N - i) (hseen : seen.card ≤ i)
    (hwidth : ∀ b, (pool.filter fun x => f x = b).card ≤ w) :
    mass f pool seen t ≤ cap N w i t := by
  induction t generalizing i pool seen with
  | zero => simp [mass, cap]
  | succ t ih =>
    rw [mass, cap]
    calc
      _ ≤ ∑ x ∈ pool, step f seen x * cap N w (i + 1) t := by
        apply Finset.sum_le_sum
        intro x hx
        apply Nat.mul_le_mul_left
        apply ih
        · rw [Finset.card_erase_of_mem hx, hpool, Nat.sub_sub]
        · exact (Finset.card_insert_le _ _).trans (Nat.succ_le_succ hseen)
        · intro b
          exact (Finset.card_le_card
            (Finset.filter_subset_filter _ (Finset.erase_subset _ _))).trans (hwidth b)
      _ ≤ _ := by
        rw [← Finset.sum_mul, ← hpool]
        exact Nat.mul_le_mul_right _ (step_sum f pool seen hseen hwidth)

/-- One sample suffices for all summands. Each summand pays its full-space
moment even if the good event depends on that very summand. -/
theorem common_rank_bound {Ω P : Type*} (samples good : Finset Ω) (terms : Finset P)
    (cost : P → Ω → ℕ) (R S : ℕ)
    (hne : 0 < samples.card) (hsub : good ⊆ samples)
    (hgood : samples.card ≤ 2 * good.card) (hterms : terms.card ≤ S)
    (hrank : ∀ a ∈ good, R ≤ ∑ p ∈ terms, cost p a)
    (hmoment : ∀ p ∈ terms, ∑ a ∈ samples, cost p a ≤ 4 * S * samples.card) :
    R ≤ 8 * S ^ 2 := by
  have h : good.card * R ≤ terms.card * (4 * S * samples.card) := by
    calc
      _ = ∑ _ ∈ good, R := by rw [Finset.sum_const, nsmul_eq_mul, Nat.cast_id]
      _ ≤ ∑ a ∈ good, ∑ p ∈ terms, cost p a := Finset.sum_le_sum hrank
      _ = ∑ p ∈ terms, ∑ a ∈ good, cost p a := Finset.sum_comm
      _ ≤ ∑ _ ∈ terms, 4 * S * samples.card :=
        Finset.sum_le_sum (fun p hp =>
          (Finset.sum_le_sum_of_subset hsub).trans (hmoment p hp))
      _ = _ := by rw [Finset.sum_const, nsmul_eq_mul, Nat.cast_id]
  apply Nat.le_of_mul_le_mul_right _ hne
  calc
    _ ≤ R * (2 * good.card) := Nat.mul_le_mul_left R hgood
    _ = 2 * (good.card * R) := by ring
    _ ≤ 2 * (S * (4 * S * samples.card)) :=
      Nat.mul_le_mul_left _ (h.trans (Nat.mul_le_mul_right _ hterms))
    _ = _ := by ring

#print axioms mass_le_cap
#print axioms common_rank_bound

end PlantedDepth
