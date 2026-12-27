import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Image
import Mathlib.Algebra.Group.Subgroup.Basic

namespace ProjectionGap

open scoped Classical
noncomputable section

abbrev Bit := ZMod 2

variable {V I J : Type} [Fintype I] [Fintype J]

/-- The disjoint coordinates of the blocks need not exhaust the row. -/
def par (f : I × J ↪ V) (x : V → Bit) (i : I) : Bit :=
  ∑ j, x (f (i,j))

def rows (f : I × J ↪ V) (C : AddSubgroup (I → Bit)) :
    AddSubgroup (V → Bit) where
  carrier := {x | par f x ∈ C}
  zero_mem' := by
    change par f 0 ∈ C
    have e : par f 0 = 0 := by ext; simp [par]
    rw [e]
    exact C.zero_mem
  add_mem' := by
    intro x y hx hy
    change par f (x+y) ∈ C
    have e : par f (x+y) = par f x + par f y := by
      ext; simp [par, Finset.sum_add_distrib]
    rw [e]
    exact C.add_mem hx hy
  neg_mem' := by
    intro x hx
    change par f (-x) ∈ C
    have e : par f (-x) = -(par f x) := by ext; simp [par, Finset.sum_neg_distrib]
    rw [e]
    exact C.neg_mem hx

def projects (C : AddSubgroup (I → Bit)) (s : ℕ) : Prop :=
  ∀ A : Finset I, A.card ≤ s → ∀ x : I → Bit,
    ∃ c ∈ C, ∀ i ∈ A, c i = x i

/-- Realize any prescribed addresses, repairing one unexposed position
in each block whose total parity still needs changing. -/
theorem realize [Nonempty J] (f : I × J ↪ V) (C : AddSubgroup (I → Bit))
    {s : ℕ} (hc : projects C s) (S : Finset V)
    (hs : S.card < (s+1)*Fintype.card J) (x : V → Bit) :
    ∃ y ∈ rows f C, ∀ v ∈ S, y v = x v := by
  let A := Finset.univ.filter fun i => ∀ j, f (i,j) ∈ S
  have small : A.card ≤ s := by
    have count : (A ×ˢ (Finset.univ : Finset J)).card ≤ S.card := by
      apply Finset.card_le_card_of_injOn f
      · intro a ha
        exact (Finset.mem_filter.mp (Finset.mem_product.mp ha).1).2 a.2
      · exact f.injective.injOn
    rw [Finset.card_product, Finset.card_univ] at count
    by_contra bad
    have big : s + 1 ≤ A.card := by omega
    exact (not_lt_of_ge ((Nat.mul_le_mul_right _ big).trans count)) hs
  obtain ⟨c, cin, keeps⟩ := hc A small (par f x)
  have missing : ∀ i, ∃ j, f (i,j) ∈ S → c i = par f x i := by
    intro i
    by_cases h : ∀ j, f (i,j) ∈ S
    · exact ⟨Classical.arbitrary J, fun _ =>
        keeps i (Finset.mem_filter.mpr ⟨Finset.mem_univ _,h⟩)⟩
    · obtain ⟨j,hj⟩ := not_forall.mp h
      exact ⟨j, fun hj' => (hj hj').elim⟩
  choose pos hpos using missing
  let adjust (v : V) := ∑ i, if f (i, pos i) = v then c i - par f x i else 0
  have get (i : I) (j : J) : adjust (f (i,j)) =
      if pos i = j then c i - par f x i else 0 := by
    unfold adjust
    rw [Finset.sum_eq_single i]
    · simp
    · intro k _ ne
      simp [ne]
    · simp
  refine ⟨fun v => x v + adjust v, ?_, ?_⟩
  · change par f _ ∈ C
    suffices h : par f (fun v => x v + adjust v) = c from h.symm ▸ cin
    funext i
    simp only [par, Finset.sum_add_distrib, get]
    simp [par, add_sub_cancel]
  · intro v hv
    suffices adjust v = 0 by simp [this]
    apply Finset.sum_eq_zero
    intro i _
    split
    next he =>
      rw [hpos i (he.symm ▸ hv),sub_self]
    next => rfl

variable [Fintype V]

def view (D : AddSubgroup (V → Bit)) (S : Finset V) (x : D) (i : S) : Bit :=
  x.val i.val

abbrev fiber (D : AddSubgroup (V → Bit)) (S : Finset V) (p : S → Bit) :=
  { x : D // view D S x = p }

variable [Nonempty J]

/-- All patterns in the stated range have exactly the same multiplicity. -/
theorem uniform (f : I × J ↪ V) (C : AddSubgroup (I → Bit))
    {s : ℕ} (hc : projects C s) (S : Finset V)
    (hs : S.card < (s+1)*Fintype.card J) (p : S → Bit) :
    Fintype.card (rows f C) =
      2^S.card * Fintype.card (fiber (rows f C) S p) := by
  let D := rows f C
  have eq (q : S → Bit) : Fintype.card (fiber D S q) = Fintype.card (fiber D S p) := by
    let target (v : V) := if h : v ∈ S then p ⟨v,h⟩ - q ⟨v,h⟩ else 0
    obtain ⟨u,hu,hit⟩ := realize f C hc S hs target
    let w : D := ⟨u,hu⟩
    have shift (i : S) : w.val i.val = p i - q i := by
      rw [show w.val = u from rfl, hit i.val i.property]
      simp [target, i.property]
    apply Fintype.card_congr
    exact {
      toFun := fun x => ⟨x.val + w, by
        funext i
        change x.val.val i.val + w.val i.val = p i
        have prev : x.val.val i.val = q i := congrFun x.property i
        rw [shift, prev, add_sub_cancel]⟩
      invFun := fun x => ⟨x.val - w, by
        funext i
        change x.val.val i.val - w.val i.val = q i
        have prev : x.val.val i.val = p i := congrFun x.property i
        rw [shift, prev, sub_sub_cancel]⟩
      left_inv := fun x => Subtype.ext (add_sub_cancel_right x.val w)
      right_inv := fun x => Subtype.ext (sub_add_cancel x.val w) }
  calc
    _ = Fintype.card (Σ q, fiber D S q) :=
      (Fintype.card_congr (Equiv.sigmaFiberEquiv (view D S))).symm
    _ = ∑ _q : S → Bit, Fintype.card (fiber D S p) := by
      rw [Fintype.card_sigma]
      exact Finset.sum_congr rfl (fun q _ => eq q)
    _ = _ := by simp [Fintype.card_fun, Bit, ZMod.card, D]

/-- Moving the parity constraints by any coordinate permutation preserves
the cardinality of the ambient row family. -/
def permute (f : I × J ↪ V) (C : AddSubgroup (I → Bit)) (e : V ≃ V) :
    rows f C ≃ rows (f.trans e.toEmbedding) C where
  toFun x := ⟨fun v => x.val (e.symm v), by
    change par (f.trans e.toEmbedding) (fun v => x.val (e.symm v)) ∈ C
    have hx : par f x.val ∈ C := x.property
    have same : par (f.trans e.toEmbedding) (fun v => x.val (e.symm v)) = par f x.val := by
      funext i
      simp [par]
    rw [same]
    exact hx⟩
  invFun x := ⟨fun v => x.val (e v), x.property⟩
  left_inv x := by ext; simp
  right_inv x := by ext; simp

theorem matching (f : I × J ↪ V) (C : AddSubgroup (I → Bit)) (e : V ≃ V)
    {s : ℕ} (hc : projects C s) (S : Finset V)
    (hs : S.card < (s+1)*Fintype.card J) (p q : S → Bit) :
    Fintype.card (fiber (rows f C) S p) =
    Fintype.card (fiber (rows (f.trans e.toEmbedding) C) S q) := by
  have eq := Fintype.card_congr (permute f C e)
  rw [uniform f C hc S hs p, uniform _ C hc S hs q] at eq
  exact Nat.eq_of_mul_eq_mul_left (by exact Nat.pow_pos (by decide)) eq

#print axioms realize
#print axioms uniform
#print axioms matching
end
end ProjectionGap
