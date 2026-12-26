import Transfer

/- Lean 4.19.0. Import the sibling neg-sign-sound/Transfer.lean, which models
   a permutation by the two sets of selected half-paths P and Q. -/
namespace Adaptive
open SignedExchange

variable {I J E : Type}

inductive Bit (I J E : Type) where
  | left (v : I)
  | right (v : J)
  | u (e : E)
  | v (e : E)
  | l (e : E)
  | a (e : E)
  | r (e : E)
  | b (e : E)

def bit (x : Board I J E) : Bit I J E → Prop
  | .left i => x.leftLoop i
  | .right j => x.rightLoop j
  | .u e => x.u e
  | .v e => x.v e
  | .l e => x.l e
  | .a e => x.a e
  | .r e => x.r e
  | .b e => x.b e

def inA : Bit I J E → Bool
  | .left _ | .u _ | .a _ | .r _ | .b _ => true
  | .right _ | .v _ | .l _ => false

/-- The larger path set cannot add an edge. At its left label the smaller
set already uses an edge and the larger one can use at most one. -/
theorem sandwich {i : E → I} {P Q Y : E → Prop}
    (uniq : single i Q) (bal : ∀ v, hits i P v ↔ hits i Q v)
    (lo : ∀ e, P e → Y e) (hi : ∀ e, Y e → Q e) :
    P = Y ∧ Q = Y := by
  have rev (e : E) (he : Q e) : P e := by
    obtain ⟨d, hd, hp⟩ := (bal (i e)).mpr ⟨e, rfl, he⟩
    exact uniq d e hd (hi d (lo d hp)) he ▸ hp
  exact ⟨funext fun e => propext ⟨lo e, fun h => rev e (hi e h)⟩,
         funext fun e => propext ⟨fun h => lo e (rev e h), hi e⟩⟩

variable {i : E → I} {j : E → J} {Y P Q : E → Prop} {x : Board I J E}

/-- Even a subset on the untouched alphabet suffices. The other alphabet
is arbitrary. There is no hypothesis on the weight of the hybrid. -/
theorem fixed_halves (w : Witness i j x P Q) (side : Bool)
    (fixed : ∀ b, inA b = side → bit x b → bit (hybrid i j Y Y) b) :
    P = Y ∧ Q = Y := by
  cases side
  · apply sandwich w.left.back w.left.balance
    · exact fun e hp => fixed (.l e) rfl (w.first e hp).1
    · intro e hy
      apply Classical.byContradiction
      exact fun hn => fixed (.v e) rfl (w.secondLoop e hn) hy
  · apply And.symm
    apply sandwich w.left.out (fun v => (w.left.balance v).symm)
    · exact fun e hq => fixed (.b e) rfl (w.second e hq).2
    · intro e hy
      apply Classical.byContradiction
      exact fun hn => fixed (.u e) rfl (w.firstLoop e hn) hy

theorem completion (ok : PM i j x) (side : Bool)
    (fixed : ∀ b, inA b = side → bit x b → bit (hybrid i j Y Y) b) :
    ∀ b, bit (hybrid i j Y Y) b → bit x b := by
  obtain ⟨P,Q,w⟩ := ok
  obtain ⟨rfl,rfl⟩ := fixed_halves w side fixed
  intro b
  cases b with
  | left v => exact w.left.idle v
  | right v => exact w.right.idle v
  | u e => exact w.firstLoop e
  | v e => exact w.secondLoop e
  | l e => exact fun h => (w.first e h).1
  | a e => exact fun h => (w.first e h).2
  | r e => exact fun h => (w.second e h).1
  | b e => exact fun h => (w.second e h).2

/-- The context is from Y, the replacement from X. Their union is x.
An entry absent from the context must come from the replacement. -/
theorem transfer {X : E → Prop} (part context : Bit I J E → Prop)
    (side : Bool) (sameSide : ∀ b, part b → inA b ≠ side)
    (src : ∀ b, part b → bit (hybrid i j X X) b)
    (dst : ∀ b, context b → bit (hybrid i j Y Y) b)
    (paste : ∀ b, bit x b ↔ part b ∨ context b) (ok : PM i j x)
    (b : Bit I J E) (selected : bit (hybrid i j Y Y) b) (lost : ¬ context b) :
    part b ∧ bit (hybrid i j X X) b := by
  have fixed (a : Bit I J E) (ha : inA a = side) (hx : bit x a) :
      bit (hybrid i j Y Y) a := by
    rcases (paste a).mp hx with h | h
    · exact False.elim (sameSide a h ha)
    · exact dst a h
  have hp := ((paste b).mp (completion ok side fixed b selected)).resolve_right lost
  exact ⟨hp, src b hp⟩

#print axioms sandwich
#print axioms fixed_halves
#print axioms completion
#print axioms transfer
end Adaptive
