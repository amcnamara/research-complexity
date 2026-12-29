import Cube

namespace Survivor

variable {I : Type} {v : Nat → Word I} {d u : Nat}

/-- A certified expression with time delay h and sign b. Reserve one
    extra earlier time so the alternating pairs are always valid. -/
def delay (v : Nat → Word I) (d u h : Nat) (i e : I) (b : Bool) :=
  ∀ t, d+h+1 ≤ t → t ≤ u → v t i = (v (t-h) e ^^ b)

def forward (v : Nat → Word I) (d u : Nat) (i j : I) (b : Bool) :=
  ∀ t, d ≤ t → t+1 ≤ u → v (t+1) i = (v t j ^^ b)

def backward (v : Nat → Word I) (d u : Nat) (i j : I) (b : Bool) :=
  ∀ t, d ≤ t → t+1 ≤ u → v t i = (v (t+1) j ^^ b)

variable {i j k l : I} {a b c : Bool} {h : Nat}
theorem start (i : I) : delay v d u 0 i i false :=
  fun _ _ _ => by simp

theorem extend (run : delay v d u h i j a) (s : forward v d u j k b) :
    delay v d u (h+1) i k (b ^^ a) := by
  intro t lo hi
  have eq := s (t-(h+1)) (by omega) (by omega)
  rw [show t-(h+1)+1 = t-h by omega] at eq
  rw [run t (by omega) hi,eq,Bool.xor_assoc]

theorem alternate (run : delay v d u h i j a) (s : forward v d u j k b)
    (p : backward v d u k l c) : delay v d u h i l (c ^^ b ^^ a) := by
  intro t lo hi
  have f := s (t-h-1) (by omega) (by omega)
  have g := p (t-h-1) (by omega) (by omega)
  rw [show t-h-1+1 = t-h by omega] at f g
  rw [run t lo hi,f,g]
  simp only [Bool.xor_assoc]

theorem signedPeriod {r : Nat} (one : delay v d u h i j a)
    (two : delay v d u r i j b) (lt : r < h) :
    delay v d u h i j a ∧
    ∀ t, d+h+1 ≤ t → t ≤ u → v t i = (v (t-(h-r)) i ^^ (b ^^ a)) := by
  refine ⟨one,?_⟩
  intro t lo hi
  have eq := two (t-(h-r)) (by omega) (by omega)
  rw [show t-(h-r)-r = t-h by omega] at eq
  rw [one t lo hi,eq]
  cases a <;> cases b <;> cases v (t-h) j <;> rfl

/-- A collision within a single delay, after two different counts of
    alternating pairs, yields an actual bounded return of the same node.
    Use the partial-graph walk only where every traversed row is regular. -/
theorem returnTime {A : Type} (next : A → A) (x : A) {s t n : Nat}
    (lt : s < t) (short : 2*t ≤ n)
    (same : next^[2*s] x = next^[2*t] x) :
    ∃ q, 0 < q ∧ q ≤ n ∧ next^[q] (next^[2*s] x) = next^[2*s] x := by
  refine ⟨2*t-2*s,by omega,by omega,?_⟩
  rw [← Function.iterate_add_apply,show 2*t-2*s+2*s = 2*t by omega,same]

#print axioms extend
#print axioms alternate
#print axioms signedPeriod
#print axioms returnTime
end Survivor
