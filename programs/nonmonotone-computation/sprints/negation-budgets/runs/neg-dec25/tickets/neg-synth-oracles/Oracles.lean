import Std

namespace ReplyTransfer

/- One fixed original run. The call data flag is the frozen fact y = π
   or g(y) = 1 on that run. Only the control and the external ordinary
   gates must be re-evaluated during the directed simulation. -/
inductive Gate where
  | source (value : Bool)
  | both (i j : Nat)
  | either (i j : Nat)
  | call (z : Nat) (dataFlag : Bool)

def Earlier (a : Nat) : Gate → Prop
  | .source _ => True
  | .both i j | .either i j => i < a ∧ j < a
  | .call z _ => z < a

def evalAt (x : Nat → Bool) (replacement : Option Bool) : Gate → Bool
  | .source b => b
  | .both i j => x i && x j
  | .either i j => x i || x j
  | .call z f => x z && replacement.getD f

def Dir (pos a b : Bool) : Prop :=
  if pos then a = true → b = true else b = true → a = true

/-- No oracle obligation at a site with a false original control. -/
def Forced (pos : Bool) (x : Nat → Bool) (o : Bool) : Gate → Prop
  | .call z f => x z = true → Dir pos f o
  | _ => True

private theorem both {pos a b c d : Bool}
    (ha : Dir pos a b) (hc : Dir pos c d) : Dir pos (a && c) (b && d) := by
  revert ha hc
  cases pos <;> cases a <;> cases b <;> cases c <;> cases d <;> simp [Dir]

private theorem either {pos a b c d : Bool}
    (ha : Dir pos a b) (hc : Dir pos c d) : Dir pos (a || c) (b || d) := by
  revert ha hc
  cases pos <;> cases a <;> cases b <;> cases c <;> cases d <;> simp [Dir]

private theorem guarded {pos a b c d : Bool}
    (ha : Dir pos a b) (hc : a = true → Dir pos c d) :
    Dir pos (a && c) (b && d) := by
  revert ha hc
  cases pos <;> cases a <;> cases b <;> cases c <;> cases d <;> simp [Dir]

/-- All admissible evaluations of the shared sources, node by node.
    Wire indices may repeat without restriction, even as later controls. -/
theorem directed (size : Nat) (pos : Bool) (gate : Nat → Gate)
    (x y o : Nat → Bool) (ord : ∀ i, i < size → Earlier i (gate i))
    (before : ∀ i, i < size → x i = evalAt x none (gate i))
    (after : ∀ i, i < size → y i = evalAt y (some (o i)) (gate i))
    (allowed : ∀ i, i < size → Forced pos x (o i) (gate i)) :
    ∀ i, i < size → Dir pos (x i) (y i) := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hi
    have ho := ord i hi
    have hf := allowed i hi
    have prev (j : Nat) (lt : j < i) := ih j lt (Nat.lt_trans lt hi)
    rw [before i hi, after i hi]
    cases hg : gate i with
    | source a => cases pos <;> simp [evalAt, Dir]
    | both j k =>
      rw [hg] at ho
      exact both (prev j ho.1) (prev k ho.2)
    | either j k =>
      rw [hg] at ho
      exact either (prev j ho.1) (prev k ho.2)
    | call j f =>
      rw [hg] at hf ho
      exact guarded (prev j ho) hf

#print axioms directed

end ReplyTransfer

namespace GuardCount

variable {α β ι : Type}

/-- The union of a list of predicates bounded individually on the same domain. -/
private theorem unionCount (U : List α) (pred : ι → α → Bool) (M : Nat)
    (names : List ι) (h : ∀ j ∈ names, U.countP (pred j) ≤ M) :
    U.countP (fun a => names.any fun j => pred j a) ≤ names.length * M := by
  induction names with
  | nil =>
    have ez : U.countP (fun _ => false) = 0 := List.countP_eq_zero.mpr (by simp)
    simp [ez]
  | cons j js ih =>
    have hu (p q : α → Bool) (A : List α) :
        A.countP (fun a => p a || q a) ≤ A.countP p + A.countP q := by
      induction A with
      | nil => simp
      | cons a A ha =>
        simp only [List.countP_cons]
        cases hp : p a <;> cases hq : q a <;> simp [hp, hq] <;> omega
    have h₁ := h j List.mem_cons_self
    have h₂ := ih fun i hi => h i (List.mem_cons_of_mem j hi)
    simp only [List.length_cons, List.any_cons, Nat.succ_mul]
    exact Nat.le_trans (hu _ _ _) (by omega)

private theorem pairs (U : List α) (V : List β) (bad : α → β → Bool)
    (heavy : α → Bool) (cap : Nat)
    (h : ∀ a ∈ U, heavy a = false → V.length ≤ V.countP (bad a) + cap) :
    U.length * V.length ≤ (U.map fun a => V.countP (bad a)).sum +
      U.length * cap + U.countP heavy * V.length := by
  induction U with
  | nil => simp
  | cons a U ih =>
    have t := ih fun x hx => h x (List.mem_cons_of_mem a hx)
    simp only [List.length_cons, Nat.succ_mul, List.map_cons, List.sum_cons,
      List.countP_cons, Nat.add_mul]
    cases e : heavy a with
    | true => simp only [if_true, Nat.one_mul]; omega
    | false =>
      have p := h a List.mem_cons_self e
      simp only [Bool.false_eq_true, if_false, Nat.zero_mul]
      omega

/-- U lists positives with a selected simultaneous certificate, V lists negatives
    passing every required zero. B j v says that v allows certificate j.
    'bad' is the union of the oracle rectangles on these pairs.
    The survival estimate for one fixed certificate is an explicit premise. -/
theorem locality [DecidableEq ι] (U : List α) (V : List β) (names : List ι)
    (use : α → ι) (B : ι → β → Bool) (bad : α → β → Bool) (cap M : Nat)
    (chosen : ∀ a ∈ U, use a ∈ names)
    (outside : ∀ a ∈ U, ∀ v ∈ V, bad a v = false → B (use a) v = true)
    (thin : ∀ j ∈ names, cap < V.countP (B j) →
      U.countP (fun a => decide (use a = j)) ≤ M) :
    U.length * V.length ≤ (U.map fun a => V.countP (bad a)).sum +
      U.length * cap + names.length * M * V.length := by
  let pred := fun (j : ι) (a : α) =>
    decide (cap < V.countP (B j)) && decide (use a = j)
  have per : ∀ j ∈ names, U.countP (pred j) ≤ M := by
    intro j hj
    by_cases large : cap < V.countP (B j)
    · simpa [pred, large] using thin j hj large
    · have ez : U.countP (pred j) = 0 := List.countP_eq_zero.mpr (by simp [pred, large])
      omega
  have bound := unionCount U pred M names per
  let heavy := fun a => names.any fun j => pred j a
  have light (a) (ha : a ∈ U) (e : heavy a = false) :
      V.length ≤ V.countP (bad a) + cap := by
    have small : V.countP (B (use a)) ≤ cap := by
      apply Nat.le_of_not_lt
      intro big
      have he : heavy a = true := List.any_eq_true.mpr
        ⟨use a, chosen a ha, by simp [pred, big]⟩
      simp [e] at he
    have cov (L : List β) (sub : ∀ v ∈ L, v ∈ V) :
        L.length ≤ L.countP (bad a) + L.countP (B (use a)) := by
      induction L with
      | nil => simp
      | cons v vs ih =>
        have t := ih fun x hx => sub x (List.mem_cons_of_mem v hx)
        simp only [List.length_cons, List.countP_cons]
        cases h : bad a v with
        | true => simp only [if_true]; omega
        | false =>
          have hb := outside a ha v (sub v List.mem_cons_self) h
          simp [hb]
          omega
    have := cov V fun _ hx => hx
    omega
  exact Nat.le_trans (pairs U V bad heavy cap light)
    (Nat.add_le_add_left (Nat.mul_le_mul_right _ bound) _)

#print axioms locality

end GuardCount

namespace ReplyTransfer

def vote (g z p : Bool) : Bool := (g && z) || (z && p) || (g && p)

/-- At most one of the two marker requirements applies at a given input. -/
theorem splitVote (pos g z p newG newZ a c : Bool)
    (hg : Dir pos g newG) (hz : Dir pos z newZ)
    (ha : g = false → z = true → Dir pos p a)
    (hc : g = true → z = false → Dir pos p c) :
    Dir pos (vote g z p) ((newG && newZ) || (newZ && a) || (newG && c)) := by
  have base : Dir pos (vote g z p) ((g && z) || (z && a) || (g && c)) := by
    cases g <;> cases z <;> simp [vote] at * <;>
      first | exact ha | exact hc | cases pos <;> simp [Dir]
  have eq (b : Bool) : Dir pos b b := by cases pos <;> simp [Dir]
  have move := either (either (both hg hz) (both hz (eq a))) (both hg (eq c))
  cases pos <;> simp only [Dir, if_true, Bool.false_eq_true, if_false] at *
  · exact fun h => base (move h)
  · exact fun h => move (base h)

/-- On negatives the threshold may be true and additions may create a matching. -/
theorem oneVote (pos g z p newZ a : Bool)
    (low : pos = true → g = false) (hz : Dir pos z newZ)
    (ha : g = false → z = true → Dir pos p a) :
    Dir pos (vote g z p) (newZ && a) := by
  cases pos <;> cases g <;> cases z <;> simp [Dir, vote] at *
  all_goals simp_all

#print axioms splitVote
#print axioms oneVote

end ReplyTransfer

namespace ReplyTransfer

/-- Hold the control and the oracle vector fixed inside D. A directed
    guard on the original board and query stays directed on the diagonal. -/
theorem diagonal {Board : Type} (sub : Board → Board → Prop) (x y : Board)
    (D : Board → Board → Bool) (pos answer : Bool)
    (inside : sub y x)
    (full : pos = true → answer = true → y = x)
    (mono : ∀ a b c, sub a b → D a c = true → D b c = true)
    (correct : Dir pos answer (D x y)) : Dir pos answer (D y y) := by
  cases pos with
  | false =>
    intro h
    exact correct (mono y x y inside h)
  | true =>
    intro h
    have same := full rfl h
    exact (congrArg (fun a => D a y) same).trans (correct h)

#print axioms diagonal

end ReplyTransfer
