import Loss
/- The coordinates charged in the new matrix are fixed in order. Each
   step must have two different slices and its chosen side must remain
   nonconstant. No condition is imposed on fan-out or the other side. -/
namespace LateBlock

variable {α : Type} {P : Wire α → Prop}

def path : (h : Nat) → Wire (Dom α h) → Wire α → Prop
  | 0, f, g => f = g
  | h+1, f, g => ∃ i : Bool,
      (f ∘ withBit i) ≠ (f ∘ withBit (!i)) ∧ path h (f ∘ withBit i) g

theorem pathLower {h c : Nat} {f : Wire (Dom α h)} {g : Wire α}
    (nc : ¬ K g) (lb : Lower P g c) (steps : path h f g) :
    ¬ K f ∧ Lower (inputs P h) f (c+h) := by
  induction h with
  | zero =>
    change f = g at steps
    subst f
    exact ⟨nc,lb⟩
  | succ h ih =>
    obtain ⟨i,neq,rest⟩ := steps
    obtain ⟨varied,bound⟩ := ih rest
    constructor
    · rintro ⟨v,e⟩
      exact neq (by rw [e]; rfl)
    · intro n made
      obtain ⟨m,r,le⟩ := firstLoss (bitSlice (inputs P h) i (!i)) made varied neq
      have := bound m r
      omega

/-- Two unused coordinates were 11 at all affected positions. Restrict
    first to 1 (keep the fault), then to 0 (restore the original). -/
theorem cornerLoss {c : Nat} {g : Wire α} {f : Wire (Bool × Bool × α)}
    (nc : ¬ K g) (lb : Lower P g c)
    (left : ∀ b x, f (false,b,x) = g x)
    (bottom : ∀ x, f (true,false,x) = g x)
    (diff : ∃ x, f (true,true,x) ≠ g x) :
    Lower (raw (raw P)) f (c+2) := by
  apply (pathLower (h := 2) (f := f) nc lb ?_).2
  obtain ⟨x,hx⟩ := diff
  refine ⟨true, fun e => hx ((congrFun e (true,x)).trans (left true x)),
    false, fun e => hx ((congrFun e x).symm.trans (bottom x)), ?_⟩
  exact funext bottom

#print axioms pathLower
#print axioms cornerLoss
end LateBlock
