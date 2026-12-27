import Std

/-!
One row of the ternary edge extraction. The unspecified erased-active
column is allowed an arbitrary value. Coefficients are integral here,
which suffices after clearing denominators in any finite rational matrix.
-/
namespace LiftProducts.Cube
variable {I : Type} [DecidableEq I]

structure Edge (I : Type) where
  dir : I
  fill : I → Bool

def endpoint (e : Edge I) (u : Bool) (i : I) :=
  if i = e.dir then u else e.fill i

def erase (a : I → Bool) (j i : I) : Option Bool :=
  if i = j then none else some (a i)

def full (a : I → Bool) (i : I) := some (a i)

def meets (e : Edge I) (a : I → Bool) : Prop :=
  ∀ i, i ≠ e.dir → a i = e.fill i

def compatible (e : Edge I) (w : I → Option Bool) (u : Bool) : Prop :=
  w e.dir = some u ∧
  ∀ i, i ≠ e.dir → w i = none ∨ w i = some (e.fill i)

def same (e f : Edge I) : Prop :=
  e.dir = f.dir ∧ ∀ i, i ≠ e.dir → e.fill i = f.fill i

open Classical in
noncomputable def term (f : Edge I) (a : I → Bool) (h : (I → Option Bool) → Int) :=
  if meets f a then h (full a) - h (erase a f.dir) else 0

def Valid (e : Edge I) (h : (I → Option Bool) → Int) (g : Bool → Int) : Prop :=
  ∀ w u, compatible e w u → h w = g u

theorem recover (e : Edge I) (h : (I → Option Bool) → Int) (g : Bool → Int)
    (valid : Valid e h g) (u : Bool) : h (full (endpoint e u)) = g u := by
  apply valid
  exact ⟨by simp [full, endpoint], fun i hi => .inr (by simp [full, endpoint, hi])⟩

theorem otherDir (e f : Edge I) (h : (I → Option Bool) → Int) (g : Bool → Int)
    (valid : Valid e h g) (u : Bool) (ne : e.dir ≠ f.dir) :
    term f (endpoint e u) h = 0 := by
  unfold term
  split
  · have he : h (erase (endpoint e u) f.dir) = g u := by
      apply valid
      refine ⟨by simp [erase, endpoint, ne], ?_⟩
      intro i hi
      by_cases hf : i = f.dir
      · exact .inl (by simp [erase, hf])
      · exact .inr (by simp [erase, endpoint, hi, hf])
    rw [recover e h g valid u, he]
    omega
  · rfl

theorem diagonal (e f : Edge I) (h : (I → Option Bool) → Int) (g : Bool → Int)
    (valid : Valid e h g) (eq : same e f) :
    term f (endpoint e true) h - term f (endpoint e false) h = g true - g false := by
  have hm (u : Bool) : meets f (endpoint e u) := by
    intro i hi
    rw [← eq.1] at hi
    simp [endpoint, hi, eq.2 i hi]
  have er : erase (endpoint e true) f.dir = erase (endpoint e false) f.dir := by
    funext i
    by_cases hi : i = e.dir <;> simp [erase, endpoint, ← eq.1, hi]
  simp only [term, if_pos (hm _), er, recover e h g valid]
  omega

theorem offDiagonal (e f : Edge I) (h : (I → Option Bool) → Int) (g : Bool → Int)
    (valid : Valid e h g) (ne : ¬same e f) :
    term f (endpoint e true) h - term f (endpoint e false) h = 0 := by
  by_cases hd : e.dir = f.dir
  · have miss (u : Bool) : ¬meets f (endpoint e u) := by
      intro hm
      apply ne
      refine ⟨hd, ?_⟩
      intro i hi
      have eq := hm i (by rwa [← hd])
      simpa [endpoint, hi] using eq
    simp [term, miss]
  · rw [otherDir e f h g valid true hd, otherDir e f h g valid false hd]
    rfl

#print axioms diagonal
#print axioms offDiagonal
end LiftProducts.Cube
