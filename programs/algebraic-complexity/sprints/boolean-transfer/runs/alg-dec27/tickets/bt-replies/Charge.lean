import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators

/- Each b chooses its own first separating question. Only column b of
that question is required to agree on the sparse down-set. The common
factorization is required just on the settings used by the functional. -/
namespace ReplyCharge
open Finset

variable {B U A K J F : Type*} [Fintype B] [DecidableEq B] [Field F]

def mono (F : Type*) [Field F] (s x : Finset B) : F :=
  if s ⊆ x then 1 else 0

def value (v : Finset B → F) (x : Finset B) : F :=
  ∑ s : Finset B, mono F s x * v s

theorem vanish (v : Finset B → F) (s : Finset B)
    (h : ∀ x ⊆ s, value v x = 0) : v s = 0 := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    have hs := h s (Subset.refl _)
    unfold value at hs
    rw [sum_eq_single_of_mem s (mem_univ _)] at hs
    · simpa [mono] using hs
    intro t _ ts
    by_cases sub : t ⊆ s
    · rw [ih t (Finset.ssubset_iff_subset_ne.mpr ⟨sub, ts⟩)
        (fun x hx => h x (hx.trans sub)), mul_zero]
    · simp [mono, sub]

variable [Fintype U]

/-- The residual vanishes on the down-set. Kill only forbidden
supports within the degree budget. -/
theorem cancel (legal : Finset B → Prop) (D : ℕ) (X : U → Finset B) (w : U → F)
    (down : ∀ s, legal s → ∀ t ⊆ s, legal t)
    (kill : ∀ s, ¬legal s → s.card ≤ D → ∑ u, w u * mono F s (X u) = 0)
    (v : Finset B → F) (deg : ∀ s : Finset B, D < s.card → v s = 0)
    (ok : ∀ x, legal x → value v x = 0) :
    ∑ u, w u * value v (X u) = 0 := by
  unfold value
  simp_rw [mul_sum, ← mul_assoc]
  rw [sum_comm]
  apply sum_eq_zero
  intro s _
  rw [← sum_mul]
  by_cases yes : legal s
  · rw [vanish v s (fun x sub => ok x (down s yes x sub)), mul_zero]
  by_cases small : s.card ≤ D
  · rw [kill s yes small, zero_mul]
  rw [deg s (lt_of_not_ge small), mul_zero]

variable [Fintype A] [DecidableEq A] [Fintype K]

/-- At each setting sum all start masks and all end masks, with no
increase in the common left index. The right side can depend on j. -/
theorem terminals {S T : Type*} [Fintype S] [Fintype T]
    (L : S → K → F) (R : J → T → K → F) (j : J) :
    (∑ s, ∑ t, ∑ k, L s k * R j t k) =
      ∑ k, (∑ s, L s k) * (∑ t, R j t k) := by
  simp_rw [sum_mul, mul_sum]
  rw [sum_comm (f := fun k s => ∑ t, L s k * R j t k)]
  exact sum_congr rfl fun _ _ => sum_comm

/-- A indexes the separated labels under test, J questions, B test bits,
U joint settings (including blank toggles), K coordinates of the shared
products. The mask polynomial is given as baseline + target + residual.
Each selected column can use its own weights on the common settings. -/
theorem shared (legal : Finset B → Prop) (D : ℕ) (X : U → Finset B)
    (w : A → U → F)
    (key : A → Finset B) (first : A → J) (z : J → F)
    (P : J → A → A → Finset B → F)
    (down : ∀ s, legal s → ∀ t ⊆ s, legal t)
    (kill : ∀ b s, ¬legal s → s.card ≤ D → ∑ u, w b u * mono F s (X u) = 0)
    (base : ∀ b, ∑ u, w b u * z (first b) = 0)
    (signal : ∀ b, ∑ u, w b u * mono F (key b) (X u) = 1)
    (reached : ∀ a b x, legal x → P (first b) a b x =
      z (first b) + (if a = b then 1 else 0) * mono F (key b) x)
    (poly : ∀ a b, ∃ v : Finset B → F, (∀ s, D < s.card → v s = 0) ∧
      ∀ x, P (first b) a b x =
        z (first b) + (if a = b then 1 else 0) * mono F (key b) x + value v x)
    (L : U → A → K → F) (R : U → J → K → A → F)
    (factor : ∀ u j a b, P j a b (X u) = ∑ k, L u a k * R u j k b) :
    Fintype.card A ≤ Fintype.card U * Fintype.card K := by
  let M : Matrix A (U × K) F := fun a i => L i.1 a i.2
  let N : Matrix (U × K) A F := fun i b => w b i.1 * R i.1 (first b) i.2 b
  have eq : M * N = 1 := by
    ext a b
    obtain ⟨v, deg, pv⟩ := poly a b
    have ok : ∀ x, legal x → value v x = 0 := by
      intro x hx
      have e := pv x
      rw [reached a b x hx] at e
      exact add_eq_left.mp e.symm
    rw [Matrix.mul_apply, Fintype.sum_prod_type, Matrix.one_apply]
    change (∑ u, ∑ k, L u a k * (w b u * R u (first b) k b)) = _
    have term (u : U) : (∑ k, L u a k * (w b u * R u (first b) k b)) =
        w b u * P (first b) a b (X u) := by
      rw [factor, mul_sum]
      exact sum_congr rfl fun _ _ => mul_left_comm _ _ _
    simp_rw [term, pv, mul_add]
    rw [sum_add_distrib, sum_add_distrib, base b,
        cancel legal D X (w b) down (kill b) v deg ok, zero_add, add_zero]
    split
    · simpa using signal b
    · simp
  have r := (Matrix.rank_mul_le_left M N).trans (Matrix.rank_le_card_width M)
  rwa [eq, Matrix.rank_one, Fintype.card_prod] at r

#print axioms vanish
#print axioms cancel
#print axioms terminals
#print axioms shared
end ReplyCharge
