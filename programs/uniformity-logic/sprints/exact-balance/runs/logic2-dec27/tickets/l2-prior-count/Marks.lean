import Std

/- Invariance for two-variable formulas under explicit response maps.
   Atom denotes the index type of atomic observations on a pair.
   The input relations, response maps and graph interpretations are hypotheses. -/
namespace MarkTests

inductive Form (Atom : Type) where
  | test : Atom → Form Atom
  | neg : Form Atom → Form Atom
  | conj : Form Atom → Form Atom → Form Atom
  | manyX : Nat → Form Atom → Form Atom
  | manyY : Nat → Form Atom → Form Atom

variable {A V W : Type}

def AtLeast (k : Nat) (P : V → Prop) : Prop :=
  ∃ f : Fin k → V, (∀ i j, f i = f j → i = j) ∧ ∀ i, P (f i)

theorem carry {k : Nat} {P : V → Prop} {Q : W → Prop}
    (g : V → W) (inj : ∀ i j, g i = g j → i = j)
    (h : ∀ i, P i → Q (g i)) (enough : AtLeast k P) : AtLeast k Q := by
  obtain ⟨f, hf, he⟩ := enough
  exact ⟨fun i => g (f i), fun i j e => hf i j (inj _ _ e), fun i => h _ (he i)⟩

def eval (a : A → V → V → Prop) : Form A → V → V → Prop
  | .test t, x, y => a t x y
  | .neg f, x, y => ¬eval a f x y
  | .conj f g, x, y => eval a f x y ∧ eval a g x y
  | .manyX k f, _, y => AtLeast k fun u => eval a f u y
  | .manyY k f, x, _ => AtLeast k fun v => eval a f x v

def Replies (R : V → W → Prop) : Prop :=
  (∃ g : V → W, (∀ i j, g i = g j → i = j) ∧ ∀ i, R i (g i)) ∧
  (∃ g : W → V, (∀ i j, g i = g j → i = j) ∧ ∀ i, R (g i) i)

theorem lift {P : V → Prop} {Q : W → Prop} {R : V → W → Prop} (k : Nat)
    (maps : Replies R) (h : ∀ i j, R i j → (P i ↔ Q j)) :
    AtLeast k P ↔ AtLeast k Q := by
  obtain ⟨⟨f, hf, rf⟩, ⟨g, hg, rg⟩⟩ := maps
  exact ⟨carry f hf (fun i => (h _ _ (rf i)).mp),
         carry g hg (fun j => (h _ _ (rg j)).mpr)⟩

theorem invariant (a : A → V → V → Prop) (b : A → W → W → Prop)
    (R : V → V → W → W → Prop)
    (atoms : ∀ x y u v, R x y u v → ∀ t, a t x y ↔ b t u v)
    (moveX : ∀ x y u v, R x y u v → Replies (fun i j => R i y j v))
    (moveY : ∀ x y u v, R x y u v → Replies (fun i j => R x i u j))
    (f : Form A) : ∀ x y u v, R x y u v → (eval a f x y ↔ eval b f u v) := by
  induction f with
  | test t => exact fun x y u v h => atoms x y u v h t
  | neg f ih =>
    intro x y u v h
    exact not_congr (ih x y u v h)
  | conj f g ih jh =>
    intro x y u v h
    exact and_congr (ih x y u v h) (jh x y u v h)
  | manyX k f ih =>
    intro x y u v h
    simp only [eval]
    exact lift k (moveX x y u v h) (fun i j ij => ih i y j v ij)
  | manyY k f ih =>
    intro x y u v h
    simp only [eval]
    exact lift k (moveY x y u v h) (fun i j ij => ih x i u j ij)

#print axioms invariant
end MarkTests
