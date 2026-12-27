import GrayRows
import Mathlib.Data.Finset.Card

/-!
The interval includes both rows at each end. Its left occurrence at j
places its first bit in row j-1. A layer only knows the row number.
-/
namespace CarryRows
open Finset

def live (D i k : ℕ) := occ D k ≤ i+1 ∧ i ≤ occ D (k+1)

theorem occMono {D : ℕ} (hD : 0 < D) : StrictMono (occ D) := by
  intro k l h
  exact Nat.mul_lt_mul_of_pos_right (by omega : 2*k+1 < 2*l+1) hD

theorem overlap {D i k l : ℕ} (hD : 0 < D)
    (hk : live D i k) (hl : live D i l) (lt : k < l) :
    l = k+1 ∧ i ≤ occ D l := by
  have h := hk.2.trans ((occMono hD).monotone (show k+1 ≤ l from lt))
  refine ⟨?_,h⟩
  by_contra ne
  have gap : occ D (k+1)+2 ≤ occ D (k+2) := by
    unfold occ
    linarith
  have high := gap.trans ((occMono hD).monotone (show k+2 ≤ l by omega))
  have lo := hk.2
  have hi := hl.1
  omega

theorem phaseUnique {D i k l : ℕ} (hD : 0 < D)
    (hk : live D i k) (hl : live D i l) (eq : k%2 = l%2) : k = l := by
  rcases lt_trichotomy k l with lt|e|gt
  · have := (overlap hD hk hl lt).1
    omega
  · exact e
  have := (overlap hD hl hk gt).1
  omega

variable {a : ℕ}
def left (D : Fin a → ℕ) (e : Fin a × ℕ) := occ (D e.1) e.2
def slot (D : Fin a → ℕ) (i : ℕ) (e : Fin a × ℕ) : ℕ :=
  if left D e < i then e.1.val else a + (left D e - i)

theorem width (D : Fin a → ℕ) (pos : ∀ h, 0 < D h)
    (distinct : Function.Injective (left D)) (i : ℕ)
    (E : Finset (Fin a × ℕ)) (active : ∀ e ∈ E, live (D e.1) i e.2) :
    E.card ≤ a+2 := by
  rw [← card_range (a+2)]
  apply card_le_card_of_injOn (slot D i)
  · intro e he
    have lim : left D e ≤ i+1 := (active e he).1
    rw [mem_range]
    unfold slot
    split <;> omega
  rintro ⟨g,k⟩ hk ⟨h,l⟩ hl eq
  have u := active _ hk
  have v := active _ hl
  unfold slot at eq
  split_ifs at eq with first second
  · have gh : g = h := Fin.ext eq
    subst h
    change live (D g) i k at u
    change live (D g) i l at v
    change occ (D g) k < i at first
    change occ (D g) l < i at second
    rcases lt_trichotomy k l with lt|eq'|gt
    · exact False.elim ((overlap (pos g) u v lt).2.not_lt second)
    · rw [eq']
    exact False.elim ((overlap (pos g) v u gt).2.not_lt first)
  · omega
  · omega
  · apply distinct
    omega

theorem fit {n a t : ℕ} (budget : t*(a+2) < n) {q : ℕ} (cap : q ≤ a+2) :
    2^(t*q)+1 ≤ (2:ℕ)^n :=
  Nat.pow_lt_pow_right (by decide) (lt_of_le_of_lt (Nat.mul_le_mul_left t cap) budget)

end CarryRows
#print axioms CarryRows.occMono
#print axioms CarryRows.overlap
#print axioms CarryRows.phaseUnique
#print axioms CarryRows.width
#print axioms CarryRows.fit
