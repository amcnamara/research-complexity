import Std

/- One move of the bijective pebble game. After a pebble is lifted, pins
   are the remaining names and old records their prescribed images.
   next x f can include any invariant required after selecting x.
   The domain of names is partitioned by block. -/
namespace BlockReply

variable {X B : Type}

def Bij (f : X → X) : Prop :=
  (∀ x y, f x = f y → x = y) ∧ (∀ y, ∃ x, f x = y)

def Agrees (pins : X → Prop) (f g : X → X) : Prop :=
  ∀ x, pins x → f x = g x

/-- The offer must precede the choice of x. The continuation may depend
    on x, provided it agrees with the offer at every occupied name. -/
theorem announce (block : X → B) (pins : X → Prop) (old : X → X)
    (next : X → (X → X) → Prop)
    (h : ∀ b, ∃ f, Bij f ∧ (∀ x, block (f x) = block x) ∧
      Agrees pins f old ∧ (∀ x, block x = b → next x f)) :
    ∃ offer, Bij offer ∧ Agrees pins offer old ∧
      ∀ x, ∃ f, Bij f ∧ next x f ∧ Agrees (fun y => pins y ∨ y = x) f offer := by
  let moves := fun b => Classical.choose (h b)
  have spec (b) : Bij (moves b) ∧ (∀ x, block (moves b x) = block x) ∧
      Agrees pins (moves b) old ∧ (∀ x, block x = b → next x (moves b)) :=
    Classical.choose_spec (h b)
  let offer := fun x => moves (block x) x
  have fixed : Agrees pins offer old := fun x hx => (spec (block x)).2.2.1 x hx
  have within (x) : block (offer x) = block x := (spec (block x)).2.1 x
  refine ⟨offer, ⟨?_, ?_⟩, fixed, ?_⟩
  · intro x y he
    have eq : block x = block y := (within x).symm.trans
      ((congrArg block he).trans (within y))
    change moves (block x) x = moves (block y) y at he
    rw [eq] at he
    exact (spec (block y)).1.1 x y he
  · intro y
    obtain ⟨x, he⟩ := (spec (block y)).1.2 y
    have eq : block x = block y :=
      ((spec (block y)).2.1 x).symm.trans (congrArg block he)
    refine ⟨x, ?_⟩
    change moves (block x) x = y
    rw [eq]
    exact he
  · intro x
    refine ⟨moves (block x), (spec _).1, (spec _).2.2.2 x rfl, ?_⟩
    intro y hy
    rcases hy with hp | rfl
    · exact ((spec _).2.2.1 y hp).trans (fixed y hp).symm
    · rfl

#print axioms announce

end BlockReply
