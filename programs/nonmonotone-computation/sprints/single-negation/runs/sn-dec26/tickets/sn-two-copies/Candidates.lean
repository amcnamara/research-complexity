import Std

namespace CandidateWords

variable {I J X T : Type}

abbrev Word (I : Type) := I → Prop
def sub (x y : Word I) := ∀ i, x i → y i

/- Only coordinates used by labels on both sides of the selection
   need to be copied from the original word. -/
variable (test : J → Word I → Prop) (uses : J → I → Prop)

def selected (x : Word I) (i : I) := ∃ j, test j x ∧ uses j i
def other (x : Word I) (i : I) := ∃ j, ¬test j x ∧ uses j i
def choose (x : Word I) : Word I :=
  fun i => selected test uses x i ∧ (other test uses x i → x i)

theorem reconstruct
    (localOrder : ∀ j x y, (∀ i, uses j i → x i → y i) → test j x → test j y)
    (x : Word I) (j : J) :
    test j (choose test uses x) ↔ test j x := by
  constructor
  · intro yes
    by_cases original : test j x
    · exact original
    apply localOrder j _ _ _ yes
    exact fun i used h => h.2 ⟨j,original,used⟩
  intro yes
  apply localOrder j _ _ _ yes
  exact fun i used h => ⟨⟨j,yes,used⟩,fun _ => h⟩

theorem unionTerms (x : Word I) (selectedTerm : J → Word I)
    (mono : ∀ j a b, sub a b → test j a → test j b)
    (terms : ∀ j, test j x → sub (selectedTerm j) x ∧ test j (selectedTerm j)) (j : J) :
    test j (fun i => ∃ k, test k x ∧ selectedTerm k i) ↔ test j x := by
  constructor
  · apply mono
    rintro i ⟨k,hit,on⟩
    exact (terms k hit).1 i on
  intro hit
  exact mono j _ _ (fun _ h => ⟨j,hit,h⟩) (terms j hit).2

variable (B : X → Word I) (f : X → Prop)
def ordered := ∀ x y, f x → ¬f y → ¬sub (B x) (B y)

theorem exactFiber (ord : ordered B f) (x z : X) (yes : f x) (eq : B z = B x) : f z := by
  apply Classical.byContradiction
  intro no
  apply ord x z yes no
  rw [eq]
  exact fun _ h => h

def classify (candidates : Word I → T → X) (p : Word I) :=
  ∃ i, sub (B (candidates p i)) p ∧ f (candidates p i)

theorem safe (ord : ordered B f) (candidates : Word I → T → X) (p : Word I)
    (w : X) (no : ¬f w) (small : sub p (B w)) : ¬ classify B f candidates p := by
  rintro ⟨i,h,yes⟩
  exact ord _ _ yes no (fun j b => small j (h j b))

/- A one-copy input with x other ones and a selector on the middle layer. -/
theorem selector (q x b : Nat) (bit : b ≤ 1) :
    ((q+1 ≤ x+b ∨ (q ≤ x+b ∧ ¬q ≤ x)) ↔
      (q+1 ≤ x+b ∨ (q ≤ x+b ∧ b = 1))) := by omega

theorem outsideWidth (p k dl dr d a : Nat)
    (base : dl ≤ p) (left : a = p-dl) (gap : d+1 = 2*k+dl+dr) (pos : 1 ≤ dr) :
    p+k-a = k+dl ∧ d-(p+k-a) = k+dr-1 ∧ k ≤ d-(p+k-a) := by omega

#print axioms reconstruct
#print axioms unionTerms
#print axioms exactFiber
#print axioms safe
#print axioms selector
#print axioms outsideWidth
end CandidateWords
