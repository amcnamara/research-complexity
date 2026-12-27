import Std

/- Each complementary pair contributes exactly one of its two columns.
   All non-pivot contributions, including the affine offset, are fixed in z.
   The outcome list retains multiplicities even for dependent pairs. -/
namespace BalancedPairs

abbrev Word (ι : Type) := ι → Bool
abbrev Edge (ι : Type) := Word ι × Word ι

variable {ι : Type}

def add (x y : Word ι) : Word ι := fun i => xor (x i) (y i)
def diff (p : Edge ι) := add p.1 p.2

def span : List (Edge ι) → Word ι → Prop
  | [], x => x = fun _ => false
  | p :: ps, x => span ps x ∨ span ps (add x (diff p))

def independent : List (Edge ι) → Prop
  | [] => True
  | p :: ps => independent ps ∧ ¬span ps (diff p)

def outcomes : List (Edge ι) → Word ι → List (Word ι)
  | [], z => [z]
  | p :: ps, z => outcomes ps (add z p.1) ++ outcomes ps (add z p.2)

def base : List (Edge ι) → Word ι → Word ι
  | [], z => z
  | p :: ps, z => base ps (add z p.1)

private theorem cancel (x y : Word ι) : add x (add x y) = y := by
  funext i
  unfold add
  cases x i <;> cases y i <;> rfl

private theorem same (x y : Word ι) :
    add x y = (fun _ => false) ↔ x = y := by
  constructor
  · intro h
    funext i
    have u := congrFun h i
    change xor (x i) (y i) = false at u
    cases hx : x i <;> cases hy : y i <;> simp_all
  · rintro rfl
    funext i
    unfold add
    cases x i <;> rfl

private theorem commute (x y d : Word ι) :
    add (add x d) y = add (add x y) d := by
  funext i
  unfold add
  cases x i <;> cases y i <;> cases d i <;> rfl

private theorem associate (x y d : Word ι) :
    add x (add y d) = add (add x y) d := by
  funext i
  exact (Bool.xor_assoc _ _ _).symm

private theorem drop (x y d : Word ι) :
    add (add x d) (add y d) = add x y := by
  funext i
  unfold add
  cases x i <;> cases y i <;> cases d i <;> rfl

theorem span_add (ps : List (Edge ι)) (x y : Word ι) :
    span ps x → span ps y → span ps (add x y) := by
  induction ps generalizing x y with
  | nil =>
    simp only [span]
    rintro rfl rfl
    rfl
  | cons p ps ih =>
    simp only [span]
    rintro (hx | hx) (hy | hy)
    · exact .inl (ih _ _ hx hy)
    · exact .inr (by rw [← associate]; exact ih _ _ hx hy)
    · exact .inr (by rw [← commute]; exact ih _ _ hx hy)
    · exact .inl (by rw [← drop x y (diff p)]; exact ih _ _ hx hy)

private theorem base_add (ps : List (Edge ι)) (z d : Word ι) :
    base ps (add z d) = add (base ps z) d := by
  induction ps generalizing z with
  | nil => rfl
  | cons p ps ih => rw [base, base, commute, ih]

private theorem other (ps : List (Edge ι)) (p : Edge ι) (z u : Word ι) :
    add u (base ps (add z p.2)) =
      add (add u (base ps (add z p.1))) (diff p) := by
  have h : add z p.2 = add (add z p.1) (diff p) := by
    rw [diff, ← associate, cancel]
  rw [h, base_add, associate]

theorem attainable (ps : List (Edge ι)) (z u : Word ι) :
    u ∈ outcomes ps z ↔ span ps (add u (base ps z)) := by
  induction ps generalizing z with
  | nil => simp [outcomes, span, base, same]
  | cons p ps ih =>
    rw [outcomes, List.mem_append, ih, ih, base, span, other ps p z u]

theorem count (ps : List (Edge ι)) (z : Word ι) :
    (outcomes ps z).length = 2 ^ ps.length := by
  induction ps generalizing z with
  | nil => rfl
  | cons p ps ih =>
    rw [outcomes, List.length_append, ih, ih, List.length_cons,
        Nat.pow_succ, Nat.mul_two]

theorem once (ps : List (Edge ι)) (z : Word ι)
    (basis : independent ps) : (outcomes ps z).Nodup := by
  induction ps generalizing z with
  | nil => simp [outcomes]
  | cons p ps ih =>
    obtain ⟨rest, outside⟩ := basis
    rw [outcomes, List.Nodup, List.pairwise_append]
    refine ⟨ih _ rest, ih _ rest, ?_⟩
    rintro x hx y hy rfl
    rw [attainable] at hx hy
    rw [other ps p z _] at hy
    have h := span_add ps _ _ hx hy
    rw [cancel] at h
    exact outside h

end BalancedPairs

#print axioms BalancedPairs.span_add
#print axioms BalancedPairs.attainable
#print axioms BalancedPairs.count
#print axioms BalancedPairs.once
