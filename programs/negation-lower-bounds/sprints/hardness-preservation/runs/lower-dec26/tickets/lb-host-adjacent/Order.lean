import Std

/-!
Occupancy and a simultaneous exchange on arbitrary ordered leaves.
A mask, pool or small dependency set is a predicate on positions.
-/
namespace Adjacent.Order

variable {ι : Type}

def covered (family : List (ι → Bool)) (v : ι) : Bool :=
  family.any (fun f => f v)

theorem unionBound (core : List ι) (p q : ι → Bool) :
    (core.filter (fun v => p v || q v)).length ≤
    (core.filter p).length + (core.filter q).length := by
  induction core with
  | nil => simp
  | cons v vs ih =>
    cases hp : p v <;> cases hq : q v <;> simp [List.filter_cons, hp, hq] <;> omega

theorem many (core : List ι) (family : List (ι → Bool)) (j : Nat)
    (small : ∀ f ∈ family, (core.filter f).length ≤ j) :
    (core.filter (covered family)).length ≤ family.length * j := by
  induction family with
  | nil => simp [covered]
  | cons f fs ih =>
    have h := unionBound core f (covered fs)
    have a := ih (fun g hg => small g (by simp [hg]))
    have b := small f (by simp)
    rw [List.length_cons, Nat.succ_mul]
    change (core.filter (fun v => f v || covered fs v)).length ≤ _
    omega

/-- Paid positions combine the two pools and any exceptions.
The remaining list includes all prefixes and small declared sets. -/
theorem escape (core : List ι) (paid : ι → Bool) (family : List (ι → Bool))
    (j : Nat) (small : ∀ f ∈ family, (core.filter f).length ≤ j)
    (room : (core.filter paid).length + family.length * j < core.length) :
    ∃ v ∈ core, paid v = false ∧ ∀ f ∈ family, f v = false := by
  have a := many core family j small
  have b := unionBound core paid (covered family)
  apply Classical.byContradiction
  intro h
  have full : core.filter (fun v => paid v || covered family v) = core := by
    rw [List.filter_eq_self]
    intro v hv
    cases p : paid v with
    | true => simp
    | false =>
      cases c : covered family v with
      | true => simp
      | false =>
        exfalso
        apply h
        refine ⟨v,hv,p,?_⟩
        simpa [covered] using c
  rw [full] at b
  omega

abbrev Word (α : Type) := α → Prop

def upgrade (x : Word ι) (v z : ι) : Word ι :=
  fun a => (x a ∧ a ≠ v) ∨ a = z

def exchange (x : Word ι) (v : ι) (added : Word ι) : Word ι :=
  fun a => (x a ∧ a ≠ v) ∨ added a

structure Ordered (f : Word ι → Prop) (early : ι → Bool) : Prop where
  mono : ∀ x y, (∀ i, x i → y i) → f x → f y
  move : ∀ x v z, x v → ¬x z → early v = false → early z = true →
    f x → f (upgrade x v z)

/-- One set of gains works across the list, including repeated gains.
Only the shift from outside a designated prefix into it is needed. -/
theorem preserve {τ : Type} (x added : Word ι) (v : ι) (xv : x v)
    (fs : τ → Word ι → Prop) (initial : τ → ι → Bool)
    (ordered : ∀ t, Ordered (fs t) (initial t))
    (outside : ∀ t, initial t v = false)
    (gain : ∀ t, ∃ z, added z ∧ ¬x z ∧ initial t z = true) :
    ∀ t, fs t x → fs t (exchange x v added) := by
  intro t h
  obtain ⟨z,a,b,c⟩ := gain t
  apply (ordered t).mono _ _ _ ((ordered t).move x v z xv b (outside t) c h)
  intro i hi
  rcases hi with d|rfl
  · exact Or.inl d
  · exact Or.inr a

#print axioms many
#print axioms escape
#print axioms preserve
end Adjacent.Order
