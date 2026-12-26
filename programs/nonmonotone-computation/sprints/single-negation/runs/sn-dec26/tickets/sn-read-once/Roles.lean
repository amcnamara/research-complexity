import Std

/-!
Logical part of (1). The types encode raw labels, vertices and incidences
in a single rectangle group. Repeated reads and labels on both sides of
a cut are allowed. The averaging and numerical gate counts are external.
-/

namespace ReadOnce

variable {V X J : Type}

def glue (i o : X → Prop) : X → Prop := fun x => i x ∨ o x

theorem carry (i o : J → X → Prop) (marks : X → Prop)
    (full : ∀ j x, marks x → glue (i j) (o j) x)
    (same : ∀ j k x, marks x → i j x → i k x)
    (j k : J) (x : X) (h : marks x) : glue (i j) (o k) x := by
  rcases full k x h with hit | hit
  · exact .inl (same k j x h hit)
  · exact .inr hit

def occurs (i : J → X → Prop) (port : V → X) (v : V) := ∃ j, i j (port v)

theorem forbid (i o : J → X → Prop) (port : V → X) (marks : X → Prop)
    (guard : (X → Prop) → Prop) (edge : V → V → Prop)
    (full : ∀ j x, marks x → glue (i j) (o j) x)
    (same : ∀ j k x, marks x → i j x → i k x)
    (allLow : ∀ j k, ¬guard (glue (i j) (o k)))
    (high : ∀ a b, edge a b → ∀ z, (∀ x, marks x → z x) →
      z (port a) → z (port b) → guard z)
    (a b : V) (conflict : edge a b)
    (inside : occurs i port a) (outside : occurs o port b) : False := by
  obtain ⟨j, hi⟩ := inside
  obtain ⟨k, ho⟩ := outside
  exact allLow j k (high a b conflict _ (carry i o marks full same j k) (.inl hi) (.inr ho))

-- Assign a vertex supplied on both sides to the reference's inside
-- exactly if this reference supplies it there.
def side (S T ref : V → Prop) (a : V) := S a ∧ (¬T a ∨ ref a)

theorem reference (S T ref out : V → Prop)
    (hin : ∀ a, ref a → S a) (hout : ∀ a, out a → T a)
    (a : V) (seen : ref a ∨ out a) : side S T ref a ↔ ref a := by
  constructor
  · rintro ⟨_, away | hit⟩
    · exact seen.resolve_right (fun h => away (hout a h))
    · exact hit
  · exact fun h => ⟨hin a h, .inr h⟩

theorem boundary (S T ref : V → Prop) (a b : V)
    (forbidAB : S a → T b → False)
    (left : side S T ref a) (right : ¬side S T ref b) : ¬(S b ∨ T b) := by
  have absent : ¬T b := forbidAB left.1
  exact fun h => right ⟨h.resolve_right absent, .inl absent⟩

-- Rescale the pruning recurrence by M = Delta / rho. Each child
-- loses at least d/M old boundary edges and adds at most K'.
theorem tree_step (d loss gain M K' : Nat) (pos : 1 ≤ M)
    (bound : d ≤ M * K') (lost : d ≤ M * loss)
    (real : loss ≤ d) (added : gain ≤ K') : d - loss + gain ≤ M * K' := by
  by_cases h : K' ≤ loss
  · omega
  · have a := Nat.mul_le_mul_right loss pos
    have b := Nat.mul_le_mul_right (K' - loss) pos
    have c := Nat.mul_sub M K' loss
    rw [Nat.one_mul] at a b
    have e : M * loss ≤ M * K' := Nat.mul_le_mul_left M (Nat.le_of_not_ge h)
    omega

#print axioms carry
#print axioms forbid
#print axioms reference
#print axioms boundary
#print axioms tree_step

end ReadOnce
