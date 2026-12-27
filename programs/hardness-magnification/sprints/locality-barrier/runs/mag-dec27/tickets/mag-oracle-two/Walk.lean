import Std

/- Each guard is a list of Boolean affine equations required to equal true.
   The description of the start event contains no tests outside that list
   other than translations by the prescribed increments. -/
namespace AffineWalk

variable {A I : Type}

abbrev Point (A : Type) := A → Bool
abbrev Test (A : Type) := Point A → Bool

def add (x y : Point A) : Point A := fun i => xor (x i) (y i)

def Affine (f : Test A) : Prop :=
  ∀ x y z, f (add (add x y) z) = xor (xor (f x) (f y)) (f z)

def translate (v : Point A) (f : Test A) : Test A := fun x => f (add x v)

private theorem triple_translate (x y z v : Point A) :
    add (add (add x y) z) v = add (add (add x v) (add y v)) (add z v) := by
  funext i
  unfold add
  cases x i <;> cases y i <;> cases z i <;> cases v i <;> rfl

theorem translate_affine {f : Test A} (hf : Affine f) (v : Point A) :
    Affine (translate v f) := by
  intro x y z
  unfold translate
  rw [triple_translate]
  exact hf _ _ _

def satisfies (rows : List (Test A)) (x : Point A) : Prop :=
  ∀ f ∈ rows, f x = true

variable (guard : I → List (Test A)) (step : I → Point A)

def legal (x : Point A) : List I → Prop
  | [] => True
  | i :: rest => satisfies (guard i) x ∧ legal (add x (step i)) rest

def system : List I → List (Test A)
  | [] => []
  | i :: rest => guard i ++ (system rest).map (translate (step i))

theorem event (w : List I) (x : Point A) :
    legal guard step x w ↔ satisfies (system guard step w) x := by
  induction w generalizing x with
  | nil => simp [legal, system, satisfies]
  | cons i rest ih =>
    rw [legal, system, ih]
    simp only [satisfies, List.mem_append, List.mem_map]
    constructor
    · rintro ⟨h, ht⟩ f (hf | ⟨g, hg, rfl⟩)
      · exact h f hf
      · exact ht g hg
    · intro h
      exact ⟨fun f hf => h f (.inl hf),
        fun g hg => h (translate (step i) g) (.inr ⟨g, hg, rfl⟩)⟩

theorem size (r : Nat) (bound : ∀ i, (guard i).length ≤ r) (w : List I) :
    (system guard step w).length ≤ w.length * r := by
  induction w with
  | nil => simp [system]
  | cons i rest ih =>
    simp only [system, List.length_append, List.length_map, List.length_cons, Nat.succ_mul]
    have := bound i
    omega

theorem rows_affine (ha : ∀ i, ∀ f ∈ guard i, Affine f) (w : List I) :
    ∀ f ∈ system guard step w, Affine f := by
  induction w with
  | nil => simp [system]
  | cons i rest ih =>
    intro f hf
    rw [system, List.mem_append, List.mem_map] at hf
    rcases hf with hf | ⟨g, hg, rfl⟩
    · exact ha i f hf
    · exact translate_affine (ih g hg) _

/-- A finite multiset of starting points can model either uniform bits
    or the output of any finite uniform random tape. -/
noncomputable def hits (xs : List (Point A)) (p : Point A → Prop) : Nat := by
  classical
  exact (xs.filter (fun x => decide (p x))).length

noncomputable def walks (xs : List (Point A)) : List (List I) → Nat
  | [] => 0
  | w :: ws => hits xs (fun x => legal guard step x w) + walks xs ws

/-- Apply one law to the entire count of available walks. The premise
    compares only affine systems. L and R can absorb list lengths. -/
theorem transfer (samples uniformBits : List (Point A)) (r q L R : Nat)
    (bound : ∀ i, (guard i).length ≤ r)
    (ha : ∀ i, ∀ f ∈ guard i, Affine f)
    (law : ∀ rows : List (Test A), rows.length ≤ q →
      (∀ f ∈ rows, Affine f) →
      L * hits uniformBits (satisfies rows) ≤ R * hits samples (satisfies rows))
    (ws : List (List I)) (short : ∀ w ∈ ws, w.length * r ≤ q) :
    L * walks guard step uniformBits ws ≤ R * walks guard step samples ws := by
  induction ws with
  | nil => simp [walks]
  | cons w ws ih =>
    have tail := ih (fun v hv => short v (List.mem_cons_of_mem _ hv))
    have head := law (system guard step w)
      (Nat.le_trans (size guard step r bound w) (short w (by simp)))
      (rows_affine guard step ha w)
    have eq : (fun x => legal guard step x w) = satisfies (system guard step w) :=
      funext (fun x => propext (event guard step w x))
    simp only [walks, Nat.mul_add, eq]
    exact Nat.add_le_add head tail

def endpoint (x : Point A) : List I → Point A
  | [] => x
  | i :: rest => endpoint (add x (step i)) rest

theorem accepted (good : Point A → Prop)
    (move : ∀ x i, good x → satisfies (guard i) x → good (add x (step i)))
    (w : List I) (x : Point A) (start : good x)
    (ok : satisfies (system guard step w) x) : good (endpoint step x w) := by
  have run := (event guard step w x).mpr ok
  clear ok
  induction w generalizing x with
  | nil => exact start
  | cons i rest ih =>
    rw [legal] at run
    exact ih _ (move x i start run.1) run.2

/-- A representative bit reads out membership in a repetition-free walk.
    The chosen steps need only have a private representative for each label. -/
theorem records (rep : I → A)
    (unit : ∀ i j, step i (rep j) = true ↔ i = j)
    (w : List I) (distinct : w.Nodup) (x : Point A) (j : I) :
    endpoint step x w (rep j) ≠ x (rep j) ↔ j ∈ w := by
  induction w generalizing x with
  | nil => simp [endpoint]
  | cons i rest ih =>
    obtain ⟨fresh, hn⟩ := List.nodup_cons.mp distinct
    have tail := ih hn (add x (step i))
    rw [endpoint]
    by_cases e : i = j
    · subst i
      have eq : endpoint step (add x (step j)) rest (rep j) =
          add x (step j) (rep j) := by
        by_cases h : endpoint step (add x (step j)) rest (rep j) =
            add x (step j) (rep j)
        · exact h
        · exact False.elim (fresh (tail.mp h))
      rw [eq]
      simp [add, (unit j j).mpr rfl]
    · have off : step i (rep j) = false := by
        cases hv : step i (rep j) with
        | false => rfl
        | true => exact False.elim (e ((unit i j).mp hv))
      simp only [add, off, Bool.xor_false] at tail
      rw [List.mem_cons, or_iff_right (Ne.symm e)]
      exact tail

end AffineWalk

#print axioms AffineWalk.event
#print axioms AffineWalk.size
#print axioms AffineWalk.rows_affine
#print axioms AffineWalk.transfer
#print axioms AffineWalk.accepted
#print axioms AffineWalk.records
