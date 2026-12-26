import Std

/- The abstract reply rule for one failed positive separation at a time.
   A prior reply fixes a low or a high label in its weight band. -/
namespace HostOverlap

structure Cube (α : Type) where
  le : α → α → Prop
  wt : α → Nat
  band : α → Nat
  refl : ∀ x, le x x
  trans : ∀ {x y z}, le x y → le y z → le x z
  lighter : ∀ {x y}, le x y → x ≠ y → wt x < wt y
  grows : ∀ {x y}, le x y → band x ≤ band y

variable {α : Type} (C : Cube α)

def Within (a b : α) : Prop := C.le a b ∧ C.band a = C.band b

def Valid (lo hi : α → Prop) : Prop :=
  ∀ a b, hi a → lo b → ¬Within C a b

def Above (hi : α → Prop) (x : α) : Prop := ∃ a, hi a ∧ Within C a x

open Classical in
noncomputable def rank (hi : α → Prop) (x : α) : Nat :=
  2 * C.band x + if Above C hi x then 1 else 0

theorem bounds (hi : α → Prop) (x : α) :
    2 * C.band x ≤ rank C hi x ∧ rank C hi x ≤ 2 * C.band x + 1 := by
  unfold rank
  split <;> omega

theorem order (hi : α → Prop) {x y : α} (xy : C.le x y) :
    rank C hi x ≤ rank C hi y := by
  have h := C.grows xy
  by_cases e : C.band x = C.band y
  · have lift : Above C hi x → Above C hi y := by
      rintro ⟨a, ha, ax, b⟩
      exact ⟨a, ha, C.trans ax xy, b.trans e⟩
    unfold rank
    split <;> split <;> first | omega | contradiction | solve_by_elim
  · have := bounds C hi x
    have := bounds C hi y
    omega

theorem fixed {lo hi : α → Prop} (ok : Valid C lo hi) :
    (∀ x, lo x → rank C hi x = 2 * C.band x) ∧
    (∀ x, hi x → rank C hi x = 2 * C.band x + 1) := by
  constructor
  · intro x hx
    have n : ¬Above C hi x := by
      rintro ⟨a, ha, ax⟩
      exact ok a x ha hx ax
    simp [rank, n]
  · intro x hx
    have h : Above C hi x := ⟨x, hx, C.refl x, rfl⟩
    simp [rank, h]

def put (s : α → Prop) (x : α) := fun a => s a ∨ a = x

theorem probe {lo hi : α → Prop} (ok : Valid C lo hi) (x : α) :
    Valid C (put lo x) hi ∨ Valid C lo (put hi x) := by
  by_cases h : Above C hi x
  · right
    rintro a b (ha | rfl) hb ax
    · exact ok a b ha hb ax
    · obtain ⟨t, ht, ta, e⟩ := h
      exact ok t b ht hb ⟨C.trans ta ax.1, e.trans ax.2⟩
  · left
    rintro a b ha (hb | rfl) ax
    · exact ok a b ha hb ax
    · exact h ⟨a, ha, ax⟩

/- On a yes input y the upper filter is one and the lower is l.
   On a no input z the lower is zero and the upper is u.
   The last conjunct is the weight tie-break of the auxiliary order. -/
def Reversed (y z : α) (l u : Nat) : Prop :=
  let s := 3 * C.band y + l + 1
  let t := 3 * C.band z + u
  s ≤ t ∧ (s = t → C.wt y ≤ C.wt z)

theorem reply {lo hi : α → Prop} (ok : Valid C lo hi)
    (y z : α) (ne : z ≠ y) (l u : Nat) (hu : u ≤ 1)
    (below : Above C hi y → l = 1)
    (above : (∃ b, lo b ∧ Within C z b) → u = 0)
    (rev : Reversed C y z l u) :
    C.band y < C.band z ∨
    (C.band y = C.band z ∧ Valid C (put lo y) (put hi z)) := by
  unfold Reversed at rev
  dsimp only at rev
  by_cases h : C.band y < C.band z
  · exact Or.inl h
  right
  have e : C.band y = C.band z := by omega
  refine ⟨e, ?_⟩
  rintro a b (ha | rfl) (hb | rfl) ab
  · exact ok a b ha hb ab
  · have := below ⟨a, ha, ab⟩
    omega
  · have := above ⟨b, hb, ab⟩
    omega
  · have := C.lighter ab.1 ne
    omega

theorem charged {lo hi : α → Prop} (ok : Valid C lo hi) (y z : α)
    (h : C.band y < C.band z ∨ (C.band y = C.band z ∧ lo y ∧ hi z)) :
    rank C hi y + 1 ≤ rank C hi z := by
  rcases h with h | ⟨e, yl, zh⟩
  · have := bounds C hi y
    have := bounds C hi z
    omega
  · rw [(fixed C ok).1 y yl, (fixed C ok).2 z zh, e]
    exact Nat.le_refl _

inductive Walk (charge : α → α → Prop) : α → α → Nat → Prop
  | start (a) : Walk charge a a 0
  | step {a b y z n} : Walk charge a b n → C.le b y → charge y z →
      Walk charge a z (n + 1)

theorem path {hi : α → Prop} {charge : α → α → Prop}
    (inc : ∀ y z, charge y z → rank C hi y + 1 ≤ rank C hi z)
    {a b : α} {n : Nat} (walk : Walk C charge a b n) :
    rank C hi a + n ≤ rank C hi b := by
  induction walk with
  | start => simp
  | step _ h e ih =>
    have := order C hi h
    have := inc _ _ e
    omega

#print axioms reply
#print axioms probe
#print axioms charged
#print axioms path
end HostOverlap
