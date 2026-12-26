import Std.Tactic

/- The part choices left after the constant constraints in attain.md.
   Each slot is inactive or carries a panel. No panel is included in the tag. -/
namespace GroupProjection

variable {G m B : Nat}
abbrev Slots (G m B : Nat) := Fin G → Fin m → Option (Fin B)
abbrev Bits (m : Nat) := Fin m → Prop
abbrev Data (G m B : Nat) :=
  Fin G → Fin G → Fin m → Fin B → Fin B → Bits m

def display (z : Slots G m B) (b : Fin G) : Bits m :=
  fun t => ∃ v, z b t = some v

def tag (z : Slots G m B) (a b : Fin G) (s : Fin m) : Prop :=
  a < b ∧ display z a s ∧
    ∀ g t w, z g t = some w → (g = a ∧ t = s) ∨ g = b

def common (z : Slots G m B) : Prop :=
  ∀ g s t u v, z g s = some u → z g t = some v → u = v

def cross (x : Data G m B) (z : Slots G m B) : Prop :=
  ∀ a b, a < b → ∀ s t u v, z a s = some u → z b t = some v → x a b s u v t

def packed (h : Bits m → Prop) (x : Data G m B) : Prop :=
  ∃ z a b s, tag z a b s ∧ common z ∧ h (display z b) ∧ cross x z

def target (h : Bits m → Prop) (x : Data G m B) : Prop :=
  ∃ a b, a < b ∧ ∃ s u v, h (x a b s u v)

theorem sound {h : Bits m → Prop} {x : Data G m B}
    (mono : ∀ X Y : Bits m, (∀ i, X i → Y i) → h X → h Y)
    (nonempty : ∀ X, h X → ∃ t, X t) (hp : packed h x) : target h x := by
  obtain ⟨z, a, b, s, ⟨ab, ⟨u, sel⟩, _⟩, same, ok, reads⟩ := hp
  obtain ⟨t, v, tv⟩ := nonempty _ ok
  refine ⟨a, b, ab, s, u, v, mono _ _ ?_ ok⟩
  rintro i ⟨j, ij⟩
  have eq := same b i t j v ij tv
  subst j
  exact reads a b ab s i u v sel ij

open Classical in
noncomputable def choose (a b : Fin G) (s : Fin m) (u v : Fin B)
    (D : Bits m) : Slots G m B := fun g t =>
  if g = a ∧ t = s then some u else if g = b ∧ D t then some v else none

theorem cases_choose {a b g : Fin G} {s t : Fin m} {u v w : Fin B} {D : Bits m}
    (onSlot : choose a b s u v D g t = some w) :
    (g = a ∧ t = s ∧ w = u) ∨ (g = b ∧ D t ∧ w = v) := by
  unfold choose at onSlot
  split at onSlot
  · rename_i h
    exact Or.inl ⟨h.1, h.2, (Option.some.inj onSlot).symm⟩
  · split at onSlot
    · rename_i h
      exact Or.inr ⟨h.1, h.2, (Option.some.inj onSlot).symm⟩
    · contradiction

theorem complete {h : Bits m → Prop} {x : Data G m B} (ht : target h x) :
    packed h x := by
  classical
  obtain ⟨a, b, ab, s, u, v, accept⟩ := ht
  let D := x a b s u v
  let z := choose a b s u v D
  have ne : b ≠ a := by omega
  have showD : display z b = D := by
    funext t
    apply propext
    simp [display, z, choose, ne]
  refine ⟨z, a, b, s, ?_, ?_, showD.symm ▸ accept, ?_⟩
  · refine ⟨ab, ⟨u, by simp [z, choose]⟩, ?_⟩
    intro g t w slot
    rcases cases_choose slot with ⟨hg, ht, _⟩ | ⟨hg, _, _⟩
    · exact Or.inl ⟨hg, ht⟩
    · exact Or.inr hg
  · intro g i j p q first second
    rcases cases_choose first with ⟨fg, _, fp⟩ | ⟨fg, _, fp⟩ <;>
      rcases cases_choose second with ⟨sg, _, sq⟩ | ⟨sg, _, sq⟩ <;> omega
  · intro g g' lt i j p q first second
    rcases cases_choose first with ⟨fg, fi, fp⟩ | ⟨fg, _, fp⟩ <;>
      rcases cases_choose second with ⟨sg, _, sq⟩ | ⟨sg, dj, sq⟩
    · omega
    · rw [fg, sg, fi, fp, sq]
      exact dj
    · omega
    · omega

theorem projection {h : Bits m → Prop} (x : Data G m B)
    (mono : ∀ X Y : Bits m, (∀ i, X i → Y i) → h X → h Y)
    (nonempty : ∀ X, h X → ∃ t, X t) : packed h x ↔ target h x :=
  ⟨sound mono nonempty, complete⟩

theorem transcript {Q D U f live edges : Nat} (qpos : Q > 0)
    (scale : D = f + 1 + (f + 1)) (free : live ≤ f) (edge : edges ≤ Q) :
    let P := Q * (D / 2 + U)
    let W := Q * (D + 2 * U + live) + U * edges
    2 * P ≤ W ∧ W ≤ 3 * P - Q ∧ W < 3 * P := by
  have half : D / 2 = f + 1 := by omega
  have hl := Nat.mul_le_mul_left Q free
  have he := Nat.mul_le_mul_left U edge
  rw [Nat.mul_comm U Q] at he
  dsimp only
  rw [half, scale, Nat.two_mul U]
  simp only [Nat.mul_add, Nat.mul_one]
  omega

#print axioms projection
#print axioms transcript
end GroupProjection
