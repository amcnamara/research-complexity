import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.CharP.Two
import Mathlib.Tactic.Ring

namespace Selector

abbrev Bit := ZMod 2

/-- A free output, formed from the available wires. -/
inductive Form {ι : Type} : ((ι → Bit) → Bit) → Prop
  | const (c : Bit) : Form (fun _ => c)
  | input (i : ι) : Form (fun z => z i)
  | xor {a b} : Form a → Form b → Form (fun z => a z + b z)

/-- The fresh output has index none. Every old wire stays available. -/
def append {ι : Type} (z : ι → Bit) (v : Bit) : Option ι → Bit
  | none => v
  | some i => z i

/-- A straight-line description with exactly g products and free affine forms. -/
inductive Computes : (ι : Type) → ℕ → ((ι → Bit) → Bit) → Prop
  | done {ι f} : @Form ι f → Computes ι 0 f
  | gate {ι g a b f} : @Form ι a → Form b → Computes (Option ι) g f →
      Computes ι (g+1) (fun z => f (append z (a z * b z)))

variable {X ι : Type} [AddCommGroup X]

def Aff (a : X → Bit) : Prop := ∀ h, ∃ c, ∀ x, a (x+h) = a x + c

def Parallel (a b : X → Bit) : Prop := Aff a ∧ ∃ c, ∀ x, b x = a x + c

theorem parallel_const (c : Bit) : Parallel (fun _ : X => c) (fun _ => c) :=
  ⟨fun _ => ⟨0, fun _ => (add_zero c).symm⟩, 0, fun _ => (add_zero c).symm⟩

theorem Parallel.plus {a b c d : X → Bit} (p : Parallel a b) (q : Parallel c d) :
    Parallel (fun x => a x + c x) (fun x => b x + d x) := by
  constructor
  · intro h
    obtain ⟨i, hi⟩ := p.1 h
    obtain ⟨j, hj⟩ := q.1 h
    exact ⟨i+j, fun x => by simp only [hi, hj]; ring⟩
  · obtain ⟨i, hi⟩ := p.2
    obtain ⟨j, hj⟩ := q.2
    exact ⟨i+j, fun x => by simp only [hi, hj]; ring⟩

def Wires (u v : X → ι → Bit) : Prop :=
  ∀ i, Parallel (fun x => u x i) (fun x => v x i)

theorem Wires.form {u v : X → ι → Bit} {f} (h : Wires u v) (p : Form f) :
    Parallel (fun x => f (u x)) (fun x => f (v x)) := by
  induction p with
  | const c => exact parallel_const c
  | input i => exact h i
  | xor _ _ a b => exact a.plus b

theorem Wires.extend {u v : X → ι → Bit} {a b} (h : Wires u v) (p : Parallel a b) :
    Wires (fun x => append (u x) (a x)) (fun x => append (v x) (b x)) := by
  intro i
  cases i with
  | none => exact p
  | some i => exact h i

/-- Degree strictly below k, expressed as vanishing of k differences. -/
def Below : ℕ → (X → Bit) → Prop
  | 0, f => ∀ x, f x = 0
  | k+1, f => ∀ h, Below k (fun x => f (x+h) + f x)

variable {k : ℕ} {a b : X → Bit}

theorem low_zero (n : ℕ) : Below n (fun _ : X => 0) := by
  induction n with
  | zero => exact fun _ => rfl
  | succ _ ih =>
    rw [Below]
    intro h
    simpa using ih

theorem Below.raise (p : Below k a) : Below (k+1) a := by
  induction k generalizing a with
  | zero =>
    rw [Below] at p
    simp only [Below]
    simp [p]
  | succ n ih =>
    rw [Below] at p ⊢
    exact fun h => ih (p h)

theorem Below.plus (p : Below k a) (q : Below k b) : Below k (fun x => a x + b x) := by
  induction k generalizing a b with
  | zero =>
    rw [Below] at p q ⊢
    simp [p, q]
  | succ n ih =>
    rw [Below] at p q ⊢
    intro h
    have := ih (p h) (q h)
    convert this using 1
    funext x
    ring

theorem Below.mul_aff (p : Below k b) (q : Aff a) :
    Below (k+1) (fun x => a x * b x) := by
  induction k generalizing a b with
  | zero =>
    rw [Below] at p
    simpa [p] using low_zero (X := X) 1
  | succ n ih =>
    rw [Below]
    intro h
    obtain ⟨c,hc⟩ := q h
    have hs : Aff (fun x => a (x+h)) := by
      intro t
      obtain ⟨e, he⟩ := q t
      exact ⟨e, fun x => by dsimp only; rw [add_right_comm, he]⟩
    have scale : Below (n+1) (fun x => c * b x) := by
      rcases (show ∀ i : Bit, i = 0 ∨ i = 1 by decide) c with rfl | rfl
      · simpa using low_zero (X := X) (n+1)
      · simpa using p
    rw [Below] at p
    convert (ih (p h) hs).plus scale using 1
    funext x
    rw [hc]
    exact (show ∀ i j m n : Bit,
      (i+j)*m + i*n = (i+j)*(m+n) + j*n by decide) _ _ _ _

theorem Aff.low (p : Aff a) : Below 2 a := by
  simp only [Below]
  intro h t x
  obtain ⟨c,hc⟩ := p h
  rw [hc, hc x, add_right_comm (a (x+t)), CharTwo.add_self_eq_zero, zero_add,
    add_right_comm (a x), CharTwo.add_self_eq_zero, zero_add, CharTwo.add_self_eq_zero]

theorem Parallel.low (p : Parallel a b) : Below 2 (fun x => a x * b x) := by
  obtain ⟨c,hc⟩ := p.2
  have hb : ∀ i j : Bit, i * (i+j) = if j = 0 then i else 0 := by decide
  simp only [hc,hb]
  split
  · exact p.1.low
  · exact low_zero 2

/-- In both evaluations an AND can be written using the very same first factor. -/
theorem common {c d : X → Bit} (p : Parallel a b) (q : Parallel c d) :
    ∃ l r t : X → Bit, Aff l ∧ Parallel r t ∧
      (∀ x, a x * c x = l x * r x) ∧ (∀ x, b x * d x = l x * t x) := by
  obtain ⟨i,hi⟩ := p.2
  obtain ⟨j,hj⟩ := q.2
  by_cases h : i = 0
  · exact ⟨a,c,d,p.1,q,fun _ => rfl,fun x => by rw [hi,h,add_zero]⟩
  by_cases h' : j = 0
  · exact ⟨c,a,b,q.1,p,fun _ => mul_comm _ _,fun x => by rw [hj,h',add_zero,mul_comm]⟩
  have idn : ∀ x y : Bit, x * y = (1+(x+y))*x := by decide
  have both : ∀ u v x y : Bit, u ≠ 0 → v ≠ 0 →
      (x+u)*(y+v) = (1+(x+y))*(x+u) := by decide
  exact ⟨fun x => 1+(a x+c x), a, b, ((parallel_const 1).plus (p.plus q)).1, p,
    fun x => idn _ _, fun x => by rw [hi,hj]; exact both i j _ _ h h'⟩

/-- For any two parallel affine input maps the product of the two evaluations
has all differences of order g+2 zero. No hypothesis on degree or fan-out. -/
theorem product {g f} (c : Computes ι g f) {u v : X → ι → Bit} (h : Wires u v) :
    Below (g+2) (fun x => f (u x) * f (v x)) := by
  induction c with
  | done p => exact (h.form p).low
  | @gate ι g a b f p q _ ih =>
    obtain ⟨l,r,t,hl,hr,hu,hv⟩ := common (h.form p) (h.form q)
    have cut := ih (h.extend (parallel_const 0))
    have keep := ih (h.extend hr)
    convert ((cut.plus keep).mul_aff hl).plus cut.raise using 1
    funext x
    dsimp only
    rw [hu,hv]
    rcases (show ∀ i : Bit, i = 0 ∨ i = 1 by decide) (l x) with e | e
    · simp [e]
    · simp only [e, one_mul]
      exact (show ∀ i j : Bit, j = i + j + i by decide) _ _

#print axioms Selector.common
#print axioms Selector.product

end Selector
