import Gates
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Option

/-!
Encode all legal labels at once. Each of the three phases has
two agreement flags and four possible tags. Each tag leaves
one integer slot of size S.
-/

namespace TwoScan
open Label

def packed (w : Word) : Nat → Nat
  | 0 => 0
  | d+1 => 2 * packed w d + (w d).toNat

theorem packed_lt (w : Word) (d : Nat) : packed w d < 2^d := by
  induction d with
  | zero => simp [packed]
  | succ d ih =>
    rw [packed,Nat.pow_succ]
    cases w d <;> simp <;> omega

theorem unpack {w v : Word} {d : Nat} (h : Fits w d) (k : Fits v d)
    (e : packed w d = packed v d) : w = v := by
  have agree (r : Nat) (he : packed w r = packed v r) : ∀ j < r, w j = v j := by
    induction r with
    | zero => intro j hj; omega
    | succ r ih =>
      rw [packed,packed] at he
      have step : packed w r = packed v r ∧ w r = v r := by
        cases hw : w r <;> cases hv : v r <;> simp [hw,hv] at he ⊢ <;> omega
      intro j hj
      by_cases last : j = r
      · rw [last,step.2]
      · exact ih step.1 j (by omega)
  funext j
  by_cases small : j < d
  · exact agree d e j small
  · rw [h j (by omega),k j (by omega)]

namespace Layout
variable (L : Layout)

def rank : Label → Nat
  | pair _ d j _ _ => 2^d+j-1
  | wait _ j _ => j
  | load d w _ => 2^d+packed w d-1
  | keep w _ _ => packed w L.B

def tag : Label → Option Bool × Bool × Option (Option Bool)
  | pair g _ _ e p => (some g,e,some p)
  | wait g _ e => (some g,e,none)
  | load _ _ e => (none,e,none)
  | keep _ e p => (none,e,some p)

theorem rank_unique {s t : Label} (hs : L.legal s) (ht : L.legal t)
    (eq : tag s = tag t) (hr : L.rank s = L.rank t) : s = t := by
  cases s <;> cases t <;> simp only [tag,Prod.mk.injEq,Option.some.injEq] at eq <;>
    try contradiction
  case pair.pair g d j e p g' d' j' e' p' =>
    have same := Grouped.Layout.length_eq hs.2 ht.2 hr
    subst d'
    have := Nat.pow_pos (n := d) (show 0 < 2 by decide)
    simp only [rank] at hr
    rw [eq.1,eq.2.1,eq.2.2,show j=j' by omega]
  case wait.wait =>
    simp only [rank] at hr
    rw [eq.1,eq.2.1,hr]
  case load.load d w e d' v e' =>
    have same := Grouped.Layout.length_eq (packed_lt w d) (packed_lt v d') hr
    subst d'
    have := Nat.pow_pos (n := d) (show 0 < 2 by decide)
    simp only [rank] at hr
    have ww := unpack hs.2 ht.2 (by omega)
    rw [ww,eq.2.1]
  case keep.keep =>
    rw [unpack hs ht hr,eq.2.1,eq.2.2]
  all_goals simp at eq

structure Room (S : Nat) : Prop where
  digits : ∀ g, 2^L.bits g ≤ S
  word : 2^L.B ≤ S

variable {S : Nat}

theorem rank_bound (room : L.Room S) {s : Label} (h : L.legal s) : L.rank s < S := by
  have small {x d k : Nat} (hd : d < k) (hx : x < 2^d) (hs : 2^k ≤ S) : 2^d+x-1 < S := by
    have e := Nat.le_trans (Nat.pow_le_pow_right (by decide) hd) hs
    rw [Nat.pow_succ] at e
    omega
  cases s with
  | pair g _ _ _ _ => exact small h.1 h.2 (room.digits g)
  | wait g _ _ => exact Nat.lt_of_lt_of_le h (room.digits g)
  | load d w _ => exact small h.1 (packed_lt w d) room.word
  | keep w _ _ => exact Nat.lt_of_lt_of_le (packed_lt w _) room.word

abbrev Code (S : Nat) := Fin S × Option Bool × Bool × Option (Option Bool)

def encode (room : L.Room S) (s : {s // L.legal s}) : Code S :=
  (⟨L.rank s.val,L.rank_bound room s.property⟩,tag s.val)

theorem injective (room : L.Room S) : Function.Injective (L.encode room) := by
  intro s t h
  exact Subtype.ext (L.rank_unique s.property t.property (congrArg Prod.snd h)
    (congrArg (fun c : Code S => c.1.val) h))

theorem width (room : L.Room S) :
    ∃ f : {s // L.legal s} → Fin (24*S), Function.Injective f := by
  have card : Fintype.card (Code S) = 24*S := by
    simp [Code,Fintype.card_prod,Fintype.card_option]
    omega
  exact ⟨(Fintype.equivFinOfCardEq card) ∘ L.encode room,
    (Fintype.equivFinOfCardEq card).injective.comp (L.injective room)⟩

#print axioms width
end Layout
end TwoScan
