import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

namespace Forced

variable {J X I : Type}

/-- A full-pin pivot row that vanishes on all internally legal assignments
    would already be in the smaller space. Its pivot coordinates would then
    identify it with the smaller row. -/
theorem survives (small large : J → Prop) (space : (J → Bool) → Prop)
    (f g : J → Bool) (legal : X → Prop) (eval : (J → Bool) → X → Prop)
    (sub : ∀ j, small j → large j) (p : J)
    (smallRow : ∀ j, small j → (f j = true ↔ j = p))
    (largeRow : ∀ j, large j → (g j = true ↔ j = p))
    (uniqueRow : ∀ u, space u → (∀ j, small j → (u j = true ↔ j = p)) → u = f)
    (internal : (∀ x, legal x → ¬ eval g x) → space g)
    (hit : ∃ x, legal x ∧ eval f x) :
    ∃ x, legal x ∧ eval g x := by
  have agree : ∀ j, small j → (g j = true ↔ f j = true) :=
    fun j h => (largeRow j (sub j h)).trans (smallRow j h).symm
  by_contra h
  have hg : space g := internal (fun x hl he => h ⟨x,hl,he⟩)
  have eq : g = f := uniqueRow g hg (fun j hj => (agree j hj).trans (smallRow j hj))
  exact h (eq.symm ▸ hit)

/-- If there is no observed high sign requiring consistency,
    every used high sign has a transported witness. -/
theorem transportOrCost {W : Type} (lower upper costly : I → Prop)
    (support : I → W → Prop) (valid : W → Prop)
    (fromLower : ∀ i, lower i → ∃ w, support i w)
    (obstruction : ∀ i w, support i w → costly i → valid w)
    (transfer : ∀ i w, support i w → ¬ costly i → upper i)
    (read : (I → Prop) → Prop) (inc : Monotone read)
    (yes : read lower) (no : ¬ read upper) :
    ∃ i w, costly i ∧ support i w ∧ valid w := by
  by_contra h
  refine no (inc (show lower ≤ upper from ?_) yes)
  intro i hi
  obtain ⟨w,hw⟩ := fromLower i hi
  exact transfer i w hw (fun hc => h ⟨i,w,hc,hw,obstruction i w hw hc⟩)

/-- A monotone terminal can be evaluated on a different coherent
    matched word for each use. Active data agree with the upper input. -/
theorem terminal (x y : X) (p q : I → Prop)
    (read : X → (I → Prop) → Prop)
    (inc : ∀ a b, a ≤ b → read y a → read y b)
    (accept : read x p) (agree : x = y) (dom : p ≤ q) :
    read y q := by
  subst x
  exact inc _ _ dom accept

/-- More pairwise disjoint components than active groups leave one
    exterior component entirely untouched. -/
theorem untouched (components : Finset I) (mask : Finset J) (piece : I → Finset J)
    (disjoint : ∀ i ∈ components, ∀ j ∈ components, ∀ z ∈ piece i, z ∈ piece j → i = j)
    (size : mask.card < components.card) :
    ∃ i ∈ components, ∀ z ∈ piece i, z ∉ mask := by
  classical
  by_contra h
  have meet : ∀ i ∈ components, ∃ z ∈ piece i, z ∈ mask := by
    intro i hi
    by_contra hn
    exact h ⟨i,hi,fun z hz hm => hn ⟨z,hz,hm⟩⟩
  let f : ↥components → ↥mask := fun i =>
    ⟨Classical.choose (meet i.val i.property),
     (Classical.choose_spec (meet i.val i.property)).2⟩
  have mem : ∀ i : ↥components, (f i).val ∈ piece i.val :=
    fun i => (Classical.choose_spec (meet i.val i.property)).1
  have inj : Function.Injective f := by
    intro i j eq
    apply Subtype.ext
    apply disjoint i.val i.property j.val j.property (f i).val (mem i)
    rw [eq]
    exact mem j
  have weak := Fintype.card_le_of_injective f inj
  simp only [Fintype.card_coe] at weak
  exact Nat.not_le.mpr size weak

theorem padding (cap rank lost free : ℕ) (slack : rank + lost ≤ cap)
    (bound : cap ≤ free + lost) : rank ≤ free := by omega

#print axioms survives
#print axioms transportOrCost
#print axioms terminal
#print axioms untouched
#print axioms padding
end Forced
