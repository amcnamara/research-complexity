import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Abel
import Mathlib.GroupTheory.Perm.Basic

/-!
After extracting permutations from the phase checks, nonbacktracking walks
from black have the form T_d ((T_b)⁻¹ (T_a x)). The endpoint set has size
nine at every black root iff the two nontrivial permutations commute.
-/
namespace Six
set_option maxHeartbeats 3000000

-- Indices 0, 1, 2 designate the matching, H and V respectively.
abbrev Port := Fin 3
abbrev Walk := Port × Port × Port
def jump (a : Port) : ℕ := if a = 0 then 0 else if a = 1 then 1 else 4

def walks : Finset Walk :=
  Finset.univ.filter fun w => w.1 ≠ w.2.1 ∧ w.2.2 ≠ w.2.1

-- Shift all integer differences by four to avoid negative residues.
def tag (w : Walk) : ℕ := jump w.1 + jump w.2.2 + 4 - jump w.2.1
def rev (w : Walk) : Walk := (w.2.2, w.2.1, w.1)

theorem twelve : walks.card = 12 := by decide
theorem nine : (walks.image tag).card = 9 := by decide
private theorem distinct : ∀ w ∈ walks, ∀ a : Port, tag w ≠ jump a + 4 := by decide
private theorem pairs : ∀ w ∈ walks, ∀ u ∈ walks, tag w = tag u → w = u ∨ w = rev u := by
  decide

variable {X : Type} {c : ℕ}

structure Frame (X : Type) (c : ℕ) where
  big : 13 ≤ c
  phase : X → ZMod c
  step : Port → Equiv.Perm X
  matchId : step 0 = Equiv.refl X
  offset : ∀ a x, phase (step a x) = phase x + (jump a : ZMod c)

namespace Frame
variable (g : Frame X c)

def endpoint (x : X) (w : Walk) : X :=
  g.step w.2.2 ((g.step w.2.1).symm (g.step w.1 x))

def index (x y : X) : ℕ := (g.phase y + 4 - g.phase x).val

private theorem bound : ∀ a : Port, jump a ≤ 4 := by decide

theorem index_end (x : X) (w : Walk) : g.index x (g.endpoint x w) = tag w := by
  have ha := bound w.1
  have hb := bound w.2.1
  have hd := bound w.2.2
  have hc := g.big
  have ht : tag w < c := by unfold tag; omega
  have inv (b : Port) (y : X) :
      g.phase ((g.step b).symm y) = g.phase y - (jump b : ZMod c) := by
    apply eq_sub_iff_add_eq.mpr
    rw [← g.offset, Equiv.apply_symm_apply]
  have h : g.phase (g.endpoint x w) + 4 - g.phase x = (tag w : ZMod c) := by
    unfold endpoint tag
    rw [g.offset, inv, g.offset, Nat.cast_sub (by omega)]
    simp only [Nat.cast_add, Nat.cast_ofNat]
    abel
  unfold index
  rw [h, ZMod.val_natCast_of_lt ht]

theorem not_adjacent (x : X) (w : Walk) (hw : w ∈ walks) (a : Port) :
    g.endpoint x w ≠ g.step a x := by
  intro eq
  have ha := bound a
  have hc := g.big
  have h : g.phase (g.step a x) + 4 - g.phase x = ((jump a + 4 : ℕ) : ZMod c) := by
    rw [g.offset, Nat.cast_add, Nat.cast_ofNat]
    abel
  apply distinct w hw a
  rw [← g.index_end x w, eq]
  unfold index
  rw [h, ZMod.val_natCast_of_lt (by omega)]

def commute : Prop := ∀ x, g.step 2 (g.step 1 x) = g.step 1 (g.step 2 x)

private theorem slide (h : g.commute) (a b : Port) (x : X) :
    g.step a (g.step b x) = g.step b (g.step a x) := by
  have choices : ∀ i : Port, i = 0 ∨ i = 1 ∨ i = 2 := by decide
  rcases choices a with rfl|rfl|rfl <;> rcases choices b with rfl|rfl|rfl <;>
    simp only [g.matchId, Equiv.refl_apply, h x]

private theorem reverse (h : g.commute) (x : X) (w : Walk) :
    g.endpoint x (rev w) = g.endpoint x w := by
  have inv (a b : Port) (y : X) :
      g.step a ((g.step b).symm y) = (g.step b).symm (g.step a y) := by
    apply (g.step b).injective
    rw [g.slide h b a, Equiv.apply_symm_apply, Equiv.apply_symm_apply]
  change g.step w.1 ((g.step w.2.1).symm (g.step w.2.2 x)) =
    g.step w.2.2 ((g.step w.2.1).symm (g.step w.1 x))
  rw [inv, inv w.2.2, g.slide h w.1 w.2.2]

section EndpointSet
variable [DecidableEq X]
def ends (x : X) : Finset X := walks.image (g.endpoint x)

theorem index_card (x : X) : ((g.ends x).image (g.index x)).card = 9 := by
  unfold ends
  rw [Finset.image_image, show g.index x ∘ g.endpoint x = tag from funext (g.index_end x)]
  exact nine

theorem lower (x : X) : 9 ≤ (g.ends x).card := by
  rw [← g.index_card x]
  exact Finset.card_image_le

theorem bit_iff : (∀ x, (g.ends x).card = 9) ↔ g.commute := by
  constructor
  · intro size x
    have hinj := Finset.injOn_of_card_image_eq ((g.index_card x).trans (size x).symm)
    have act (a d : Port) : g.endpoint x (a, 0, d) = g.step d (g.step a x) := by
      simp [endpoint, g.matchId]
    rw [← act 1 2, ← act 2 1]
    apply hinj
    · exact Finset.mem_image_of_mem _ (show (1, 0, 2) ∈ walks by decide)
    · exact Finset.mem_image_of_mem _ (show (2, 0, 1) ∈ walks by decide)
    · rw [g.index_end, g.index_end]
      decide
  · intro h x
    have hinj : Set.InjOn (g.index x) (g.ends x : Set X) := by
      intro y hy z hz eq
      obtain ⟨w, hw, rfl⟩ := Finset.mem_image.mp hy
      obtain ⟨u, hu, rfl⟩ := Finset.mem_image.mp hz
      rw [g.index_end, g.index_end] at eq
      rcases pairs w hw u hu eq with rfl|rfl
      · rfl
      · exact g.reverse h x u
    exact (Finset.card_image_of_injOn hinj).symm.trans (g.index_card x)

#print axioms Six.Frame.not_adjacent
#print axioms Six.Frame.lower
#print axioms Six.Frame.bit_iff
end EndpointSet

-- Phase-zero decoding of Section 2. The ambient permutations H^c and
-- H^(-4) V restrict to commuting actions on the cells.
def shift (n : ℕ) : Equiv.Perm X := g.step 1 ^ n

theorem phase_shift (n : ℕ) (x : X) :
    g.phase (g.shift n x) = g.phase x + (n : ZMod c) := by
  induction n with
  | zero => simp [shift]
  | succ n ih =>
    have step : g.shift (n+1) x = g.step 1 (g.shift n x) := by
      unfold shift
      rw [pow_succ', Equiv.Perm.mul_apply]
    rw [step, g.offset, ih, Nat.cast_succ, add_assoc, show jump 1 = 1 by decide, Nat.cast_one]

def vertical (x : X) : X := (g.shift 4).symm (g.step 2 x)

theorem stays (x : X) :
    g.phase (g.shift c x) = g.phase x ∧ g.phase (g.vertical x) = g.phase x := by
  constructor
  · rw [g.phase_shift, ZMod.natCast_self, add_zero]
  · have h := g.phase_shift 4 (g.vertical x)
    unfold vertical at *
    rw [Equiv.apply_symm_apply, g.offset] at h
    exact add_right_cancel (b := ((4 : ℕ) : ZMod c)) h.symm

theorem decoded_commute (h : g.commute) (x : X) :
    g.shift c (g.vertical x) = g.vertical (g.shift c x) := by
  have compat : Function.Commute (g.step 1) g.vertical := by
    intro y
    have hp : Function.Commute (g.step 1) (g.shift 4) := by
      unfold shift
      rw [Equiv.Perm.coe_pow]
      exact (Function.Commute.refl _).iterate_right _
    apply (g.shift 4).injective
    unfold vertical
    rw [← hp, Equiv.apply_symm_apply, Equiv.apply_symm_apply, h y]
  unfold shift
  rw [Equiv.Perm.coe_pow]
  exact compat.iterate_left c x

abbrev Cells := {z : X // g.phase z = 0}

def place (iz : Fin c × g.Cells) : X := g.shift iz.1.val iz.2.val

theorem blocks : Function.Bijective g.place := by
  haveI : NeZero c := ⟨by have := g.big; omega⟩
  constructor
  · rintro ⟨i,z⟩ ⟨j,w⟩ eq
    change g.shift i.val z.val = g.shift j.val w.val at eq
    have hp := congrArg g.phase eq
    rw [g.phase_shift, g.phase_shift, z.property, w.property, zero_add, zero_add] at hp
    have hij := congrArg ZMod.val hp
    rw [ZMod.val_natCast_of_lt i.isLt, ZMod.val_natCast_of_lt j.isLt] at hij
    have e : i = j := Fin.ext hij
    subst j
    have ez : z = w := Subtype.ext ((g.shift i.val).injective eq)
    rw [ez]
  · intro x
    let i : Fin c := ⟨(g.phase x).val, ZMod.val_lt _⟩
    let z := (g.shift i.val).symm x
    have he : g.shift i.val z = x := Equiv.apply_symm_apply _ _
    have hz : g.phase z = 0 := by
      have h := g.phase_shift i.val z
      rw [he, show (i.val : ZMod c) = g.phase x from ZMod.natCast_zmod_val _] at h
      exact add_right_cancel (h.symm.trans (zero_add _).symm)
    exact ⟨(i, ⟨z, hz⟩), he⟩

theorem count [Fintype X] : Fintype.card X = c * Fintype.card g.Cells := by
  have h := Fintype.card_congr (Equiv.ofBijective g.place g.blocks)
  rw [Fintype.card_prod, Fintype.card_fin] at h
  exact h.symm

#print axioms Six.Frame.stays
#print axioms Six.Frame.decoded_commute
#print axioms Six.Frame.count

end Frame
end Six
