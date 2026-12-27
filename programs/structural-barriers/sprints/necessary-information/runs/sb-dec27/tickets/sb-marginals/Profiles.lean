import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Combinatorics.Pigeonhole

/-!
Finite part of equations (2) and (3) in marginals.md.
A column can be a local digit or an arbitrary truth table. The high
digits may jointly select any subset of blocks. An arbitrary finite
family A of valid local arrays is supplied with its injection.
-/
open Fintype
open scoped Classical
noncomputable section
namespace MarginalBlocks

-- The fibre argument is from sb-distances/Squares.lean at 7bc7b7b47.
theorem bucket {α β : Type} [Fintype α] [Fintype β] [Nonempty β] (f : α → β) :
    ∃ (A : Type) (_ : Fintype A) (g : A → α), Function.Injective g ∧
      (∀ i j, f (g i) = f (g j)) ∧ card α ≤ card β * card A := by
  let size := fun y => card {x // f x = y}
  obtain ⟨y, _, h⟩ := Finset.exists_max_image Finset.univ size Finset.univ_nonempty
  refine ⟨{x // f x = y}, inferInstance, Subtype.val, Subtype.val_injective,
    fun i j => i.property.trans j.property.symm, ?_⟩
  calc
    card α = ∑ z, size z := by
      rw [← card_congr (Equiv.sigmaFiberEquiv f), card_sigma]
    _ ≤ ∑ _z : β, size y := Finset.sum_le_sum h
    _ = _ := by simp [size]

variable {R C A H : Type} [Fintype R] [Fintype C] [Fintype A] [Fintype H]

abbrev Mask (C : Type) (i : ℕ) := {s : Finset C // s.card = i}

abbrev Pattern (C : Type) (k : ℕ) :=
  (i : Fin (k + 1)) × (s : Mask C i.val) × (↥s.val → Bool)

def coordinates (p k : ℕ) : ℕ :=
  ∑ i : Fin (k + 1), p.choose i.val * 2 ^ i.val

theorem card_pattern (C : Type) [Fintype C] (k : ℕ) :
    card (Pattern C k) = coordinates (card C) k := by
  unfold Pattern coordinates
  rw [card_sigma]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [card_sigma]
  calc
    _ = ∑ _s : Mask C i.val, 2 ^ i.val := by
      refine Finset.sum_congr rfl fun s _ => ?_
      rw [card_fun, card_bool, card_coe, s.property]
    _ = _ := by simp [Mask]

variable {k : ℕ}

def hits (row : C → Bool) (p : Pattern C k) : Prop :=
  ∀ c : ↥p.2.1.val, row c.val = p.2.2 c

def profile (x : R → C → Bool) (k : ℕ) (p : Pattern C k) : Fin (card R + 1) :=
  ⟨(Finset.univ.filter fun r => hits (x r) p).card,
    Nat.lt_succ_of_le (Finset.card_le_univ _)⟩

def total (x : H → R → C → Bool) (keep : H → Bool) (p : Pattern C k) : ℕ :=
  (Finset.univ.filter fun z : H × R => keep z.1 = true ∧ hits (x z.1 z.2) p).card

omit [Fintype C] in
theorem total_eq (x : H → R → C → Bool) (keep : H → Bool) (p : Pattern C k) :
    total x keep p = ∑ h, if keep h then (profile (x h) k p).val else 0 := by
  unfold total
  rw [← Nat.cast_id (Finset.card _), ← Finset.sum_boole, Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun h _ => ?_
  cases hh : keep h <;> simp [hh, profile, Finset.sum_boole]

/-- All choices give distinct arrays and agree on counts even with arbitrary
high-block selection. The final inequality charges every coordinate once per
block, with no independence requirement on entries of admissible arrays. -/
theorem many (H : Type) [Fintype H] (rows : A → R → C → Bool)
    (inj : Function.Injective rows) (k : ℕ) :
    ∃ (F : Type) (_ : Fintype F) (g : F → A),
      Function.Injective (fun e : H → F => fun h => rows (g (e h))) ∧
      (∀ (e f : H → F) (keep : H → Bool) (p : Pattern C k),
        total (fun h => rows (g (e h))) keep p = total (fun h => rows (g (f h))) keep p) ∧
      card A ^ card H ≤ ((card R + 1) ^ coordinates (card C) k) ^ card H * card (H → F) := by
  obtain ⟨F, instF, g, hg, key, bound⟩ := bucket (fun a => profile (rows a) k)
  letI := instF
  refine ⟨F, instF, g, ?_, ?_, ?_⟩
  · intro e f eq
    exact funext fun h => hg (inj (congrFun eq h))
  · intro e f keep p
    rw [total_eq, total_eq]
    refine Finset.sum_congr rfl fun h _ => ?_
    rw [show profile (rows (g (e h))) k = profile (rows (g (f h))) k from key _ _]
  · rw [card_fun, card_fin, card_pattern] at bound
    rw [card_fun, ← mul_pow]
    exact Nat.pow_le_pow_left bound _

/-- In a round with 2n live records, old live ranks of the chosen
parity correspond in order to n new ranks. The forward map on the
selected old rank is division by two, exactly the scratch update. -/
def thin (n : ℕ) (b : Fin 2) :
    {q : Fin (2 * n) // q.val % 2 = b.val} ≃ Fin n where
  toFun q := ⟨q.val.val / 2, by have := q.val.isLt; omega⟩
  invFun r := ⟨⟨2 * r.val + b.val, by omega⟩, by dsimp; omega⟩
  left_inv q := by
    apply Subtype.ext
    apply Fin.ext
    have := q.property
    dsimp
    omega
  right_inv r := by
    apply Fin.ext
    dsimp
    omega

theorem thin_order (n : ℕ) (b : Fin 2)
    (q r : {q : Fin (2 * n) // q.val % 2 = b.val}) :
    (thin n b q).val < (thin n b r).val ↔ q.val.val < r.val.val := by
  have := q.property
  have hr := r.property
  change q.val.val / 2 < r.val.val / 2 ↔ _
  omega

#print axioms bucket
#print axioms card_pattern
#print axioms total_eq
#print axioms many
#print axioms thin
#print axioms thin_order

end MarginalBlocks
