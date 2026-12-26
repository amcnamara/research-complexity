import Std

/-! Occurrences can use different internal coordinates. A single increase
of a pivot works even when the other comparisons increase internal bits. -/
namespace HubPivot

variable {E : Type}

def del (x : E → Prop) (e : E) : E → Prop := fun f => x f ∧ f ≠ e
def putBit (x : E → Prop) (p : E) : E → Prop := fun f => x f ∨ f = p
def swap (x Y : E → Prop) (e : E) : E → Prop := fun f => del x e f ∨ Y f

def onSupport (A : E → Prop) (g : (E → Prop) → Prop) :=
  ∀ x y, (∀ f, A f → x f → y f) → g x → g y

def agrees (I x z : E → Prop) := ∀ f, I f → (x f ↔ z f)

def sensitive (I x : E → Prop) (g : (E → Prop) → Prop) (p : E) :=
  ∃ z, agrees I x z ∧ ¬z p ∧ ¬g z ∧ g (putBit z p)

theorem lost_is_listed (x Y A I : E → Prop) (e : E)
    (g : (E → Prop) → Prop) (mono : onSupport A g)
    (outside : ¬ I e) (live : g x) (lost : ¬g (swap x Y e)) :
    A e ∧ sensitive I x g e := by
  constructor
  · apply Classical.byContradiction
    intro introH
    refine lost (mono x _ ?_ live)
    intro f af xf
    exact Or.inl ⟨xf, fun eq => introH (eq ▸ af)⟩
  · refine ⟨del x e, ?_, fun h => h.2 rfl, ?_, ?_⟩
    · exact fun f hi => ⟨fun h => ⟨h, fun eq => outside (eq ▸ hi)⟩, fun h => h.1⟩
    · exact fun h => lost (mono _ _ (fun _ _ t => Or.inl t) h)
    · refine mono x _ ?_ live
      intro f _ xf
      by_cases he : f = e
      · exact Or.inr he
      · exact Or.inl ⟨xf, he⟩

theorem gain (x z Y A I : E → Prop) (p e : E)
    (g : (E → Prop) → Prop) (mono : onSupport A g)
    (internal : agrees I x z)
    (fixed : ∀ f, A f → ¬I f → f ≠ p → (x f ↔ z f))
    (fresh : ¬ x p) (inserted : Y p)
    (off : ¬ g z) (onBit : g (putBit z p))
    (protectedBit : ¬ A e) :
    ¬ g x ∧ g (swap x Y e) := by
  have same : ∀ f, A f → f ≠ p → (x f ↔ z f) := by
    intro f af ne
    by_cases i : I f
    · exact internal f i
    · exact fixed f af i ne
  constructor
  · intro gx
    refine off (mono _ _ ?_ gx)
    intro f af xf
    exact (same f af (fun eq => fresh (eq ▸ xf))).mp xf
  · refine mono _ _ ?_ onBit
    intro f af enabled
    by_cases h : f = p
    · exact Or.inr (h.symm ▸ inserted)
    · have zf := Or.resolve_right enabled h
      exact Or.inl ⟨(same f af h).mpr zf, fun eq => protectedBit (eq ▸ af)⟩

#print axioms lost_is_listed
#print axioms gain
end HubPivot
