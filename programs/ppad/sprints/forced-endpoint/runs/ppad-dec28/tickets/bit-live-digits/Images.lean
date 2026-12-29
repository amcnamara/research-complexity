import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod

namespace LiveImages

-- Copies are possible on the tagged component only.
def gate {J : Type} (t : Bool) (u : J → Bool) := fun j => t && u j

theorem lift {V J : Type} (S P : V → V) (t : V → Bool)
    (x y : V) (u v : J → Bool) :
    ((S x, gate (t x) u) = (y, v) ∧ (P y, v) = (x, u)) ↔
    (S x = y ∧ P y = x) ∧ v = u ∧ (t x = true ∨ u = fun _ => false) := by
  simp only [Prod.mk.injEq]
  constructor
  · rintro ⟨⟨a,b⟩,c,d⟩
    refine ⟨⟨a,c⟩,d,?_⟩
    cases e : t x
    · right
      rw [← d, ← b, e]
      funext j
      rfl
    · exact Or.inl rfl
  · rintro ⟨⟨a,c⟩,rfl,h⟩
    refine ⟨⟨a,?_⟩,c,rfl⟩
    funext j
    rcases h with h|h <;> simp [h, gate]

theorem splice_gap {A B M K : ℕ} (pos : 0 < K)
    (rangeA : M ≤ A+K) (rangeB : M ≤ B+K)
    (total : min A B + 2*K ≤ M) : False := by omega

-- Each member of H is a second image. Read the input bits on D only,
-- since F needs just R and its R rows need just D.
open Finset
variable {I : Type} [Fintype I] [DecidableEq I]
abbrev Word (I : Type) := I → Bool

theorem heads (F : Word I → Word I) (R D : Finset I) (H : Finset (Word I))
    (outer : ∀ x y, (∀ i ∈ R, x i = y i) → F x = F y)
    (inner : ∀ x y, (∀ j ∈ D, x j = y j) → ∀ i ∈ R, F x i = F y i)
    (hit : ∀ z ∈ H, ∃ x, F (F x) = z) :
    H.card ≤ 2^D.card := by
  classical
  let extend (a : ↥D → Bool) := fun i => if h : i ∈ D then a ⟨i,h⟩ else false
  let f (a : ↥D → Bool) := F (F (extend a))
  have sub : H ⊆ univ.image f := by
    intro z hz
    obtain ⟨x,rfl⟩ := hit z hz
    refine mem_image.mpr ⟨fun j => x j.val, mem_univ _, outer _ _ (inner _ _ ?_)⟩
    intro j hj
    simp [extend, hj]
  have bound := (card_le_card sub).trans card_image_le
  simpa [Fintype.card_fun] using bound

theorem second {s m k H : ℕ} (room : s+4 ≤ m)
    (paths : 2^(m-1) ≤ H+1+2*2^s)
    (image : H ≤ 2^k) : m-2 ≤ k := by
  have more : 4*2^s ≤ 2^(m-2) := by
    have h := Nat.pow_le_pow_right (show 0 < 2 by decide) (show s+2 ≤ m-2 by omega)
    rw [pow_add, Nat.mul_comm] at h
    exact h
  have pos : 0 < 2^s := Nat.pow_pos (by decide)
  rw [show m-1 = (m-2)+1 by omega, pow_succ] at paths
  by_contra fail
  have a := Nat.pow_le_pow_right (show 0 < 2 by decide) (show k+1 ≤ m-2 by omega)
  rw [pow_succ] at a
  omega

-- M is m*w, L the earlier aggregate loss, U is s*w. Reserve s extra
-- coordinates (four names per coordinate) before retaining private digits.
theorem loss {M L U d : ℕ}
    (base : 1000000*L ≤ 6*M) (reserve : 1000000*U ≤ M)
    (remaining : 4*M ≤ d+L+4*U) :
    399999*M ≤ 100000*d := by omega

#print axioms lift
#print axioms splice_gap
#print axioms heads
#print axioms second
#print axioms loss
end LiveImages
