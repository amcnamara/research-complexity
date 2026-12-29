import Terminal

namespace Sole

variable {V W : Type} {s t : V} {f g : V → V}

/- Pad by giving every new word the identity pair. -/
def pad (f : V → V) : V ⊕ W → V ⊕ W
  | .inl v => .inl (f v)
  | .inr w => .inr w

theorem extend (h : Pairing s t f g) :
    Pairing (.inl s) (.inl t) (pad (W := W) f) (pad g) := by
  refine ⟨congrArg Sum.inl h.fixed, congrArg Sum.inl h.hole, ?_, ?_⟩
  · rintro (u | u) ht
    · obtain ⟨ne, eq⟩ := h.forward u (fun e => ht (congrArg _ e))
      exact ⟨fun e => ne (Sum.inl.inj e), congrArg Sum.inl eq⟩
    · exact ⟨by simp [pad], rfl⟩
  · rintro (v | v) hs
    · obtain ⟨ne, eq⟩ := h.backward v (fun e => hs (congrArg _ e))
      exact ⟨fun e => ne (Sum.inl.inj e), congrArg Sum.inl eq⟩
    · exact ⟨by simp [pad], rfl⟩

/- Relabel only the rejected-name side, leaving the slot set alone. -/
theorem transport (h : Pairing s t f g) (a : V) (p : V → V)
    (inv : ∀ x, p (p x) = x) (root : p s = s) (step : p a = t) :
    Pairing s a (f ∘ p) (p ∘ g) := by
  refine ⟨by simp [h.fixed, root], by simp [step, h.hole], ?_, ?_⟩
  · intro u ne
    have avoid : p u ≠ t := by
      intro eq
      have hh := congrArg p (eq.trans step.symm)
      exact ne (by simpa [inv] using hh)
    obtain ⟨hn, he⟩ := h.forward _ avoid
    exact ⟨hn, by simp [he, inv]⟩
  · intro v ne
    obtain ⟨hn, he⟩ := h.backward v ne
    refine ⟨?_, by simp [he, inv]⟩
    intro eq
    have hh := congrArg p eq
    exact hn (by simpa [step, inv] using hh)

/- Recognition of the two special names suffices to specify p.
   No constant containing the answer appears in the definition. -/
def recode (old fresh : V → Bool) (encode decode : V → V) (x : V) :=
  if fresh x then encode x else if old x then decode x else x

theorem change (h : Pairing s t f g) (a : V) (st : s ≠ t) (sa : s ≠ a) (ta : t ≠ a)
    (old fresh : V → Bool) (encode decode : V → V)
    (ho : ∀ x, old x = true ↔ x = t) (hf : ∀ x, fresh x = true ↔ x = a)
    (he : encode a = t) (hd : decode t = a) :
    let p := recode old fresh encode decode
    Pairing s a (f ∘ p) (p ∘ g) := by
  let p := recode old fresh encode decode
  have pa : p a = t := by simp [p, recode, hf, he]
  have pt : p t = a := by simp [p, recode, hf, ho, ta, hd]
  have other (x : V) (xa : x ≠ a) (xt : x ≠ t) : p x = x := by
    simp [p, recode, hf, ho, xa, xt]
  apply transport h a p _ (other s sa st) pa
  intro u
  by_cases ua : u = a
  · rw [ua, pa, pt]
  by_cases ut : u = t
  · rw [ut, pt, pa]
  rw [other u ua ut, other u ua ut]

#print axioms extend
#print axioms transport
#print axioms change
end Sole
