import Std

/- Cutting one cycle of an arbitrary permutation, extending the mutual graph,
   and reading a delayed return. All bits other than the basic state can be
   grouped into one auxiliary type. -/
namespace Delay

variable {V W : Type}

def edge (S P : V → V) (u v : V) := S u = v ∧ P v = u

def stop [DecidableEq V] (z : V) (P : V → V) (v : V) :=
  if v = z then z else P v

theorem cut [DecidableEq V] (z : V) (S P : V → V)
    (r : ∀ x, P (S x) = x) (l : ∀ x, S (P x) = x) (moves : S z ≠ z)
    (u v : V) :
    edge S (stop z P) u v ↔ S u = v ∧ u ≠ P z := by
  constructor
  · rintro ⟨h,g⟩
    refine ⟨h, fun e => ?_⟩
    rw [e,l] at h
    subst v
    have zz : z = P z := by simpa [stop] using g.trans e
    exact moves ((congrArg S zz).trans (l z))
  · rintro ⟨h,ne⟩
    subst v
    have hn : S u ≠ z := fun e => ne (by rw [← e, r])
    exact ⟨rfl, by simp [stop, hn, r]⟩

def append (S : V → V) (w : V → W) (x : V × W) := (S x.1, w (S x.1))

theorem extension (S P : V → V) (w : V → W) (x y : V × W) :
    edge (append S w) (append P w) x y ↔
      edge S P x.1 y.1 ∧ x.2 = w x.1 ∧ y.2 = w y.1 := by
  rcases x with ⟨x,b⟩
  rcases y with ⟨y,c⟩
  simp only [edge, append, Prod.mk.injEq]
  constructor
  · rintro ⟨⟨e,f⟩,⟨g,h⟩⟩
    exact ⟨⟨e,g⟩,by rw [← h,g],by rw [← f,e]⟩
  · rintro ⟨⟨e,g⟩,h,f⟩
    exact ⟨⟨e,by rw [e,f]⟩,⟨g,by rw [g,h]⟩⟩

def triple (B : Bool) (t : Bool × Bool × Bool) : Bool × Bool × Bool :=
  (B, t.1 && !t.2.2, t.2.1)

theorem guard (a b : Bool) (t : Bool × Bool × Bool) :
    triple b (triple a t) = t ↔
      a = false ∧ b = false ∧ t = (false,false,false) := by
  rcases t with ⟨u,v,w⟩
  cases a <;> cases b <;> cases u <;> cases v <;> cases w <;> decide

/- A warning: a single direction of a round trip already includes both
   state tests. In the gate proof the trace tests force consistency. -/

def late (h period a : Nat) := h + (a+1)*period
def read (h period i : Nat) := (i-h)/period - 1

theorem window (h period a rem i : Nat) (small : rem < period)
    (lo : late h period a ≤ i) (hi : i ≤ late h period a + rem) :
    read h period i = a := by
  unfold late at lo hi
  have e : (i-h)/period = a+1 := by
    apply Nat.div_eq_of_lt_le
    · omega
    · rw [Nat.add_mul, Nat.one_mul]
      omega
  unfold read
  rw [e, Nat.add_sub_cancel]

/-- No endpoint observation at the left checkpoint is required. Either it
    is already late or the next requested interior position is guaranteed
    to come before the sink. -/
theorem alternatives (h period a rem i : Nat) (small : rem < period)
    (hi : i ≤ late h period a + rem) :
    read h period i = a ∨
      (i < max h (i+1) ∧ h ≤ max h (i+1) ∧ max h (i+1) ≤ late h period a) := by
  by_cases lo : late h period a ≤ i
  · exact Or.inl (window h period a rem i small lo hi)
  · right
    unfold late at *
    omega

#print axioms cut
#print axioms extension
#print axioms guard
#print axioms window
#print axioms alternatives

end Delay
