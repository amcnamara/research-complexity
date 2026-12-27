import Std

/-! AND wires on a full product of input spaces. All maps may be arbitrary. -/
namespace LiftProducts

variable {X Y : Type}

def Varies {Z : Type} (f : Z → Bool) : Prop :=
  (∃ z, f z = false) ∧ (∃ z, f z = true)

/-- A complemented product with both arguments varying is not a product. -/
theorem noToggle {p : X → Bool} {q : Y → Bool}
    (hp : Varies p) (hq : Varies q) (a : X → Bool) (b : Y → Bool) :
    ¬ ∀ x y, (a x && b y) = !(p x && q y) := by
  rintro h
  obtain ⟨⟨x₀,hx₀⟩,⟨x₁,hx₁⟩⟩ := hp
  obtain ⟨⟨y₀,hy₀⟩,⟨y₁,hy₁⟩⟩ := hq
  have h1 := h x₀ y₁
  have h2 := h x₁ y₀
  have h3 := h x₁ y₁
  simp [hx₀,hx₁,hy₀,hy₁] at h1 h2 h3
  simp [h2.1,h1.2] at h3

/-- A degree-two vertex with charge one passes no mixed wire. -/
theorem path {p a : X → Bool} {q b : Y → Bool}
    (h : ∀ x y, ((p x && q y) ^^ (a x && b y)) = true)
    (hp : Varies p) (hq : Varies q) : False := by
  apply noToggle hp hq a b
  intro x y
  have h' := h x y
  cases he : (p x && q y) <;> cases he' : (a x && b y) <;> simp [he,he'] at h' ⊢

def dot (p q r a b c : Bool) : Bool :=
  (p && a) ^^ (q && b) ^^ (r && c)

/-- A charge-one cubic vertex correct on the entire product has
at least one wire with one side identically true. -/
theorem cubic (p q r : X → Bool) (a b c : Y → Bool)
    (h : ∀ x y, dot (p x) (q x) (r x) (a y) (b y) (c y) = true) :
    (∀ x, p x = true) ∨ (∀ x, q x = true) ∨ (∀ x, r x = true) ∨
    (∀ y, a y = true) ∨ (∀ y, b y = true) ∨ (∀ y, c y = true) := by
  apply Classical.byContradiction
  intro hn
  simp only [not_or, Classical.not_forall, Bool.not_eq_true] at hn
  obtain ⟨⟨i,hi⟩,⟨j,hj⟩,⟨k,hk⟩,⟨l,hl⟩,⟨m,hm⟩,⟨n,hn⟩⟩ := hn
  have im := h i m
  have iN := h i n
  have jl := h j l
  have jn := h j n
  have kl := h k l
  have km := h k m
  have il := h i l
  simp [dot,hi,hj,hk,hl,hm,hn] at im iN jl jn kl km il
  simp [im.1,iN.1,jl.2,kl.2] at il

/-- A mixed product has nonzero second difference on some four corners. -/
def delta (f : X → Y → Bool) (x u : X) (y v : Y) : Bool :=
  f x y ^^ f x v ^^ f u y ^^ f u v

theorem factor (p : X → Bool) (q : Y → Bool) (x u : X) (y v : Y) :
    delta (fun i j => p i && q j) x u y v = ((p x ^^ p u) && (q y ^^ q v)) := by
  simp only [delta]
  cases p x <;> cases p u <;> cases q y <;> cases q v <;> decide

/-- The two surviving wire differences agree at every four corners
when the third wire is separated. -/
theorem pass (f g : X → Y → Bool) (p : X → Bool) (q : Y → Bool)
    (h : ∀ x y, (f x y ^^ g x y ^^ p x ^^ q y) = true)
    (x u : X) (y v : Y) : delta f x u y v = delta g x u y v := by
  have eq (i : X) (j : Y) : f i j = !(g i j ^^ p i ^^ q j) := by
    have hj := h i j
    cases hf : f i j <;> cases hg : g i j <;> cases hp : p i <;> cases hq : q j <;>
      simp [hf,hg,hp,hq] at hj ⊢
  simp only [delta,eq]
  generalize g x y = a, g x v = b, g u y = c, g u v = d, p x = e, p u = f₀, q y = i, q v = j
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f₀ <;> cases i <;> cases j <;> rfl

#print axioms noToggle
#print axioms path
#print axioms cubic
#print axioms factor
#print axioms pass
end LiftProducts
