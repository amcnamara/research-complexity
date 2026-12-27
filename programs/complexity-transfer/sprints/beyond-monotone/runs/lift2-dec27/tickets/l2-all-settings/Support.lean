import Network

/- Backwards demand through a shared binary program. Names above zero
   refer to old slots. If several consumers demand slot zero, expose the
   two operands only once. No assumption of fan-out one is used. -/
namespace Settings
open Rewire

def old : List Nat → List Nat
  | [] => []
  | 0 :: rs => old rs
  | (i+1) :: rs => i :: old rs

def step (g : Gate) (rs : List Nat) : List Nat :=
  if 0 ∈ rs then g.left :: g.right :: old rs else old rs

def support : List Gate → List Nat → List Nat
  | [], rs => rs
  | g :: gs, rs => step g (support gs rs)

theorem old_mem (i : Nat) (rs : List Nat) :
    i ∈ old rs ↔ i + 1 ∈ rs := by
  induction rs with
  | nil => simp [old]
  | cons r rs ih => cases r <;> simp [old, ih]

theorem old_count (rs : List Nat) :
    (old rs).length ≤ rs.length ∧ (0 ∈ rs → (old rs).length < rs.length) := by
  induction rs with
  | nil => simp [old]
  | cons r rs ih =>
    cases r with
    | zero => simp only [old, List.length_cons]; omega
    | succ i =>
      simp only [old, List.length_cons, List.mem_cons]
      refine ⟨Nat.succ_le_succ ih.1, fun h => Nat.succ_lt_succ (ih.2 ?_)⟩
      exact h.resolve_left (by omega)

theorem bill (gs : List Gate) (rs : List Nat) :
    (support gs rs).length ≤ gs.length + rs.length := by
  induction gs with
  | nil => simp [support]
  | cons g gs ih =>
    have h := old_count (support gs rs)
    simp only [support, step, List.length_cons]
    split
    · have drop := h.2 (by assumption)
      simp only [List.length_cons]
      omega
    · omega

def AtMost (rs : List Nat) (x y : Env) : Prop :=
  ∀ i, i ∈ rs → x i = true → y i = true

theorem demand (gs : List Gate) (rs : List Nat) (x y : Env)
    (h : AtMost (support gs rs) x y) :
    AtMost rs (run gs x) (run gs y) := by
  induction gs generalizing x y with
  | nil => exact h
  | cons g gs ih =>
    apply ih
    intro i hi
    cases i with
    | succ i =>
      have m := (old_mem i (support gs rs)).2 hi
      apply h i
      simp only [support, step]
      split <;> simp [m]
    | zero =>
      have mono : ∀ op a b c d : Bool, (a = true → c = true) →
          (b = true → d = true) → combine op a b = true → combine op c d = true := by
        decide
      exact mono _ _ _ _ _ (h g.left (by simp [support, step, hi]))
        (h g.right (by simp [support, step, hi]))

variable {I A B : Type}

/-- For a pattern, the two tapes marked 'after' are given by fixed
    constant/input substitutions. Only other settings must compare.
    Any readout needing the pattern either accesses a wire of that
    setting or itself works on the two substituted tapes. -/
theorem access (gs : List Gate) (rs : List Nat) (r : Nat) (hr : r ∈ rs)
    (label : Nat → I) (s : I) (X afterX : A → Env) (Y afterY : B → Env)
    (up : ∀ i, label i ≠ s → ∀ a, X a i = true → afterX a i = true)
    (down : ∀ i, label i ≠ s → ∀ b, afterY b i = true → Y b i = true)
    (yes : ∀ a, run gs (X a) r = true)
    (no : ∀ b, run gs (Y b) r = false) :
    s ∈ (support gs rs).map label ∨
      ((∀ a, run gs (afterX a) r = true) ∧ (∀ b, run gs (afterY b) r = false)) := by
  classical
  by_cases hs : s ∈ (support gs rs).map label
  · exact .inl hs
  have miss : ∀ i, i ∈ support gs rs → label i ≠ s :=
    fun i hi eq => hs (List.mem_map.mpr ⟨i, hi, eq⟩)
  right
  constructor
  · intro a
    exact demand gs rs (X a) (afterX a) (fun i hi => up i (miss i hi) a) r hr (yes a)
  · intro b
    cases h : run gs (afterY b) r with
    | false => rfl
    | true =>
      have bad := demand gs rs (afterY b) (Y b)
        (fun i hi => down i (miss i hi) b) r hr h
      rw [no b] at bad
      contradiction

private theorem count_subset (xs ys : List I) (hx : xs.Nodup)
    (h : ∀ i, i ∈ xs → i ∈ ys) : xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨fresh, nd⟩ := List.nodup_cons.mp hx
    have hit := h x (by simp)
    have rest : ∀ i, i ∈ xs → i ∈ ys.erase x := by
      intro i hi
      have ne : i ≠ x := by rintro rfl; contradiction
      exact (List.mem_erase_of_ne ne).mpr (h i (by simp [hi]))
    have b := ih _ nd rest
    have p : 0 < ys.length := List.length_pos_of_mem hit
    rw [List.length_erase_of_mem hit] at b
    simp only [List.length_cons]
    omega

/-- One physical program, possibly multiple outputs. The separation
    required for each pattern can use a different readout in rs. -/
theorem extractOrPay (gs : List Gate) (rs : List Nat) (label : Nat → I)
    (patterns : List I) (nd : patterns.Nodup)
    (addr : I → Nat) (hr : ∀ s, s ∈ patterns → addr s ∈ rs)
    (X afterX : I → A → Env) (Y afterY : I → B → Env)
    (up : ∀ s, s ∈ patterns → ∀ i, label i ≠ s → ∀ a,
      X s a i = true → afterX s a i = true)
    (down : ∀ s, s ∈ patterns → ∀ i, label i ≠ s → ∀ b,
      afterY s b i = true → Y s b i = true)
    (yes : ∀ s, s ∈ patterns → ∀ a, run gs (X s a) (addr s) = true)
    (no : ∀ s, s ∈ patterns → ∀ b, run gs (Y s b) (addr s) = false) :
    patterns.length ≤ gs.length + rs.length ∨
    ∃ s, s ∈ patterns ∧
      (∀ a, run gs (afterX s a) (addr s) = true) ∧
      (∀ b, run gs (afterY s b) (addr s) = false) := by
  classical
  by_cases h : ∀ s, s ∈ patterns → s ∈ (support gs rs).map label
  · have b := count_subset _ _ nd h
    rw [List.length_map] at b
    exact .inl (Nat.le_trans b (bill gs rs))
  · simp only [Classical.not_forall, not_imp] at h
    obtain ⟨s, hs, skip⟩ := h
    exact .inr ⟨s, hs, (access gs rs _ (hr s hs) label s (X s) (afterX s) (Y s)
      (afterY s) (up s hs) (down s hs) (yes s hs) (no s hs)).resolve_left skip⟩

#print axioms old_mem
#print axioms old_count
#print axioms bill
#print axioms demand
#print axioms access
#print axioms extractOrPay
end Settings
