import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Data.Nat.Basic

/-!
Price a nested chain of supports, without a restriction on the width of
the monotone encoding. The array w lists the sets of output ones.
-/
namespace MapChain

open Finset
variable {α β : Type*} [DecidableEq α] [DecidableEq β]

theorem price (w : ℕ → Finset α) (d t : ℕ)
    (nested : ∀ i < d, w i ⊆ w (i+1))
    (fresh : ∀ i < d, t ≤ (w (i+1) \ w i).card) :
    (w 0).card + d*t ≤ (w d).card := by
  induction d with
  | zero => simp
  | succ d ih =>
    have base := ih (fun i hi => nested i (by omega)) (fun i hi => fresh i (by omega))
    have n := nested d (by omega)
    have delta := fresh d (by omega)
    have inc := card_le_card n
    rw [card_sdiff n] at delta
    rw [Nat.succ_mul]
    omega

/-- The received set only gains ones. -/
def up (r : ℕ) (x y : Finset α) : Prop := x ⊆ y ∧ (y \ x).card ≤ r

theorem upward (w : ℕ → Finset α) (d r : ℕ) (readout : Finset α → ℕ)
    (nested : ∀ i < d, w i ⊆ w (i+1))
    (correct : ∀ i ≤ d, ∀ y, up r (w i) y → readout y = i) :
    d*(r+1) ≤ (w d).card := by
  have fresh : ∀ i < d, r+1 ≤ (w (i+1) \ w i).card := by
    intro i hi
    by_contra h
    have l := correct i hi.le _ ⟨nested i hi, by omega⟩
    have u := correct (i+1) hi (w (i+1)) ⟨fun _ hm => hm, by simp⟩
    omega
  have := price w d _ nested fresh
  omega

/-- Position separation is assumed, as in the pinned distance criterion. -/
theorem positions (w : ℕ → Finset α) (d E : ℕ) (project : α → β)
    (nested : ∀ i < d, w i ⊆ w (i+1))
    (sep : ∀ i < d, 2*E+1 ≤ ((w (i+1) \ w i).image project).card) :
    d*(2*E+1) ≤ (w d).card := by
  have bound := price w d (2*E+1) nested (fun i hi => (sep i hi).trans card_image_le)
  omega

/-- Sum of the certified list matrix heights at k = 2, 4, ..., 2^levels. -/
def heights (r bits : ℕ) : ℕ → ℕ
  | 0 => 0
  | l+1 => heights r bits l + 24*(r+1+2*2^(l+1)*bits)

theorem block : 2 * 19^24 < (20:ℕ)^24 := by decide

theorem exampleCost : heights 4096 20 15 = 64387560 := by decide

theorem noReadout (w : ℕ → Finset α) (readout : Finset α → ℕ)
    (nested : ∀ i < 32768, w i ⊆ w (i+1))
    (space : (w 32768).card ≤ heights 4096 20 15) :
    ¬ (∀ i ≤ 32768, ∀ y, up 4096 (w i) y → readout y = i) := by
  intro correct
  have := upward w 32768 4096 readout nested correct
  rw [exampleCost] at space
  omega

#print axioms price
#print axioms upward
#print axioms positions
#print axioms block
#print axioms exampleCost
#print axioms noReadout

end MapChain
