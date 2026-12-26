import Std

/-!
Correcting a proposed guard on sensitive inputs and using two ordered decoders.
Words are sets of present coordinates. Lists of masks, guard implementations
and circuit costs are accounted for separately in the hand proof.
-/
namespace GuardCover

abbrev Word (I : Type) := I → Prop
variable {I J : Type}
def sub (x y : Word I) := ∀ i, x i → y i
def inc (b : Word I → Prop) := ∀ x y, sub x y → b x → b y
def meet (x y : Word I) : Word I := fun i => x i ∧ y i
def join (x y : Word I) : Word I := fun i => x i ∨ y i
def sw (a b g : Word I → Prop) (x : Word I) := a x ∨ (b x ∧ ¬ g x)

variable (a b g t : Word I → Prop)
variable (ones zeros : List (Word I))

def lower (x : Word I) := a x ∨ ∃ v ∈ zeros, b (meet x v)
def upper (x : Word I) := b x ∧ ∀ u ∈ ones, a (join x u)

theorem bounds (ab : ∀ x, a x → b x) (gi : inc g) (fi : inc (sw a b g))
    (hi : ∀ u ∈ ones, g u) (lo : ∀ v ∈ zeros, ¬ g v) (x : Word I) :
    (lower a b zeros x → sw a b g x) ∧ (sw a b g x → upper a b ones x) := by
  constructor
  · rintro (ax | ⟨v, hv, bv⟩)
    · exact Or.inl ax
    · exact fi (meet x v) x (fun _ h => h.1)
        (Or.inr ⟨bv, fun g' => lo v hv (gi _ _ (fun _ h => h.2) g')⟩)
  · intro fx
    refine ⟨fx.elim (ab x) (fun h => h.1), ?_⟩
    intro u hu
    have gu := gi u (join x u) (fun _ h => Or.inr h) (hi u hu)
    exact (fi x (join x u) (fun _ h => Or.inl h) fx).resolve_right (fun h => h.2 gu)

theorem repair (ab : ∀ x, a x → b x) (gi : inc g) (fi : inc (sw a b g))
    (hi : ∀ u ∈ ones, g u) (lo : ∀ v ∈ zeros, ¬ g v)
    (under : ∀ x, ¬ a x → b x → g x → ¬ t x → ∃ u ∈ ones, sub u x)
    (over : ∀ x, ¬ a x → b x → ¬ g x → t x → ∃ v ∈ zeros, sub x v)
    (x : Word I) :
    sw (lower a b zeros) (upper a b ones) t x ↔ sw a b g x := by
  have ⟨lf, fu⟩ := bounds a b g ones zeros ab gi fi hi lo x
  constructor
  · rintro (lx | ⟨ux, nt⟩)
    · exact lf lx
    by_cases ax : a x
    · exact Or.inl ax
    refine Or.inr ⟨ux.1, fun gx => ?_⟩
    obtain ⟨u, hu, subu⟩ := under x ax ux.1 gx nt
    have e : join x u = x := funext fun i =>
      propext ⟨fun h => h.elim id (subu i), Or.inl⟩
    exact ax (e ▸ ux.2 u hu)
  · intro fx
    by_cases tx : t x
    · left
      by_cases ax : a x
      · exact Or.inl ax
      have ⟨bx, ng⟩ := fx.resolve_left ax
      obtain ⟨v, hv, subv⟩ := over x ax bx ng tx
      have e : meet x v = x := funext fun i =>
        propext ⟨And.left, fun h => ⟨h, subv i h⟩⟩
      exact Or.inr ⟨v, hv, by rw [e]; exact bx⟩
    exact Or.inr ⟨fu fx, tx⟩

variable (l u : Word J → Word I) (w : Word J → Prop)

/-- A single transition between the two constant values of the switch. -/
theorem cross (fi : inc (sw a b t))
    (ll : ∀ z, t (l z) → w z) (uu : ∀ z, w z → t (u z))
    (ord : ∀ z z', sub z z' → sub (l z) (u z'))
    (z z' : Word J) (le : sub z z') (low : ¬ w z) (high : w z')
    (yes : b (l z)) : a (u z') := by
  have h : sw a b t (l z) := Or.inr ⟨yes, fun tl => low (ll z tl)⟩
  exact (fi _ _ (ord z z' le) h).resolve_right (fun bad => bad.2 (uu z' high))

/-- Weight arithmetic for the independent copies between the padding cuts. -/
theorem sandwich {n sum threshold pop lowerWeight upperWeight : Nat}
    (lbound : lowerWeight ≤ sum) (ubound : sum ≤ upperWeight)
    (pad : pop + threshold = n) :
    (threshold ≤ lowerWeight → n ≤ pop + sum) ∧
    (n ≤ pop + sum → threshold ≤ upperWeight) := by omega

#print axioms bounds
#print axioms repair
#print axioms cross
#print axioms sandwich
end GuardCover
