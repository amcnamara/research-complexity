import Std

namespace Profiles

-- I indexes the removed vertices. Distance on them is immaterial.
variable {X I W C : Type}

structure Cut (X I : Type) where
  E : X → X → Prop
  kept : X → Prop
  del : I → X
  out : ∀ i, ¬kept (del i)
  cover : ∀ a, ¬kept a → ∃ i, del i = a
  d : X → Nat
  lip : ∀ a b, kept a → kept b → E a b → d a ≤ d b + 1
  simple : ∀ x, ¬E x x

variable (G : Cut X I)

def Far (j : Nat) (x : X) := G.kept x ∧ j < G.d x

abbrev Test (W : Type) := W → W → Prop → Prop → Prop

def hit (w : X → W) (x : X) (p : Test W) :=
  ∃ a, p (w x) (w a) (x = a) (G.E x a)

-- The relation for distinct surviving targets has two possible values.
def has (j : Nat) (c : X → C) (x : X) (t : C) (b : Bool) :=
  ∃ a, Far G j a ∧ x ≠ a ∧ c a = t ∧ (G.E x a ↔ b = true)

abbrev Next (I C : Type) := C × (I → Bool) × (C → Bool → Bool)

def Code (I : Type) : Nat → Type
  | 0 => Unit
  | j+1 => Next I (Code I j)

noncomputable def bit (p : Prop) : Bool := by
  classical
  exact decide p

theorem bitEq {p q : Prop} (h : bit p = bit q) : p ↔ q := by
  classical
  unfold bit at h
  simpa using (show (decide p = true ↔ decide q = true) by rw [h])

noncomputable def pack (j : Nat) (c : X → C) (x : X) : Next I C :=
  (c x, fun i => bit (G.E x (G.del i)), fun t b => bit (has G j c x t b))

theorem transfer {j : Nat} {c : X → C} {w : X → W}
    (old : ∀ x y, Far G j x → Far G j y → c x = c y → w x = w y)
    {x y : X} (hx : Far G (j+1) x) (hy : Far G (j+1) y)
    (eq : pack G j c x = pack G j c y) (p : Test W) :
    hit G w x p → hit G w y p := by
  have same := old x y ⟨hx.1, Nat.lt_of_succ_lt hx.2⟩
    ⟨hy.1, Nat.lt_of_succ_lt hy.2⟩ (congrArg Prod.fst eq)
  rintro ⟨a, ha⟩
  rw [same] at ha
  by_cases live : G.kept a
  · by_cases close : G.d a ≤ j
    · have diff (z : X) (hz : Far G (j+1) z) : z ≠ a := by
        intro h
        have := hz.2
        subst a
        omega
      have miss (z : X) (hz : Far G (j+1) z) : ¬G.E z a := by
        intro e
        have := G.lip z a hz.1 live e
        have := hz.2
        omega
      refine ⟨a, ?_⟩
      rwa [propext (iff_of_false (diff x hx) (diff y hy)),
           propext (iff_of_false (miss x hx) (miss y hy))] at ha
    by_cases self : x = a
    · subst a
      refine ⟨y, ?_⟩
      rwa [same, propext (iff_of_true (show x = x from rfl) (show y = y from rfl)),
           propext (iff_of_false (G.simple x) (G.simple y))] at ha
    have fa : Far G j a := ⟨live, Nat.lt_of_not_ge close⟩
    obtain ⟨b, hb⟩ : ∃ b : Bool, G.E x a ↔ b = true := by
      by_cases h : G.E x a
      · exact ⟨true, iff_of_true h rfl⟩
      · exact ⟨false, iff_of_false h (by decide)⟩
    have move : has G j c x (c a) b ↔ has G j c y (c a) b :=
      bitEq (congrArg (fun z : Next I C => z.2.2 (c a) b) eq)
    obtain ⟨v, fv, ne, cv, hv⟩ := move.mp ⟨a, fa, self, rfl, hb⟩
    refine ⟨v, ?_⟩
    rwa [old a v fa fv cv.symm, propext (iff_of_false self ne),
         propext (hb.trans hv.symm)] at ha
  obtain ⟨i, rfl⟩ := G.cover a live
  have e : G.E x (G.del i) ↔ G.E y (G.del i) :=
    bitEq (congrArg (fun z : Next I C => z.2.1 i) eq)
  have dx : x ≠ G.del i := fun f => G.out i (f ▸ hx.1)
  have dy : y ≠ G.del i := fun f => G.out i (f ▸ hy.1)
  refine ⟨G.del i, ?_⟩
  rwa [propext (iff_of_false dx dy), propext e] at ha

theorem profiles (w : Nat → X → W)
    (base : ∀ x y, Far G 0 x → Far G 0 y → w 0 x = w 0 y)
    (step : ∀ j x y, w j x = w j y → hit G (w j) x = hit G (w j) y →
      w (j+1) x = w (j+1) y) (j : Nat) :
    ∃ c : X → Code I j, ∀ x y, Far G j x → Far G j y → c x = c y → w j x = w j y := by
  induction j with
  | zero => exact ⟨fun _ => (), fun x y hx hy _ => base x y hx hy⟩
  | succ j ih =>
    obtain ⟨c, old⟩ := ih
    refine ⟨pack G j c, ?_⟩
    intro x y hx hy eq
    apply step j x y (old x y ⟨hx.1, Nat.lt_of_succ_lt hx.2⟩
      ⟨hy.1, Nat.lt_of_succ_lt hy.2⟩ (congrArg Prod.fst eq))
    funext p
    exact propext ⟨transfer G old hx hy eq p, transfer G old hy hx eq.symm p⟩

#print axioms transfer
#print axioms profiles
end Profiles
