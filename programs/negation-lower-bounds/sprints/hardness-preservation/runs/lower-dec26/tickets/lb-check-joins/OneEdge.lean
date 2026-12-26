import Std

namespace OneEdge

abbrev Word (A : Type) := A → Bool

/-- A label for every native coordinate, including isolated pairs. -/
inductive Label (K : Nat) (I : Type) where
  | fixed (b : Bool)
  | control (j : Fin K)
  | flag (j : Fin K) (u : I)

variable {K : Nat} {I E : Type}
variable (y z : Fin K → Word I)

def data (i : Fin K) (x : Word I) (j : Fin K) : Word I :=
  if j.val < i.val then z j else if j = i then x else y j

def view (lab : E → Label K I) (i : Fin K) (x : Word I) : Word E :=
  fun e => match lab e with
    | .fixed b => b
    | .control j => decide (j.val ≤ i.val)
    | .flag j u => data y z i x j u

/-- Reduce the enabled OR to the current input for every possible word. -/
theorem active (g : Word I → Prop) (no : ∀ j, ¬ g (z j))
    (i : Fin K) (x : Word I) :
    (∃ j : Fin K, j.val ≤ i.val ∧ g (data y z i x j)) ↔ g x := by
  constructor
  · rintro ⟨j, le, yes⟩
    by_cases h : j = i
    · subst j
      simpa [data] using yes
    · have lt : j.val < i.val := by omega
      exact False.elim (no j (by simpa [data, lt] using yes))
  · intro yes
    exact ⟨i, Nat.le_refl _, by simpa [data] using yes⟩

theorem sameData (i j : Fin K) (step : j.val = i.val + 1) :
    data y z i (z i) = data y z j (y j) := by
  funext a
  by_cases hi : a = i
  · subst a
    have h : i.val < j.val := by omega
    simp [data, h]
  by_cases hj : a = j
  · subst a
    have h : ¬ j.val < i.val := by omega
    simp [data, hi, h]
  have h : a.val < i.val ↔ a.val < j.val := by omega
  simp [data, h, hi, hj]

/-- One designated native edge changes. The input words y,z are shared
across all consecutive pairs. No order between them is required. -/
theorem oneEdge (lab : E → Label K I) (i j : Fin K) (step : j.val = i.val + 1)
    (p : E) (sole : ∀ e, lab e = .control j ↔ e = p) :
    view y z lab i (z i) p = false ∧ view y z lab j (y j) p = true ∧
    ∀ e, e ≠ p → view y z lab i (z i) e = view y z lab j (y j) e := by
  have hp := (sole p).mpr rfl
  have h : ¬ j.val ≤ i.val := by omega
  refine ⟨by simp [view, hp, h], by simp [view, hp], ?_⟩
  intro e ne
  unfold view
  cases eq : lab e with
  | fixed b => rfl
  | flag a u => simp [sameData y z i j step]
  | control a =>
    have diff : a ≠ j := by
      rintro rfl
      exact ne ((sole e).mp eq)
    have iff : a.val ≤ i.val ↔ a.val ≤ j.val := by omega
    simp [iff]

#print axioms active
#print axioms sameData
#print axioms oneEdge

/-- Straight-line binary DAG. After a gate, none denotes its output and
some a names any earlier wire. A wire may be read any number of times. -/
inductive DAG : Type → Nat → Type 1 where
  | out {A : Type} (a : A) : DAG A 0
  | gate {A : Type} {n : Nat} (andGate : Bool) (a b : A)
      (rest : DAG (Option A) n) : DAG A (n + 1)

def extend {A : Type} (x : Word A) (v : Bool) : Word (Option A)
  | none => v
  | some a => x a

def DAG.eval {A : Type} {n : Nat} (d : DAG A n) (x : Word A) : Bool :=
  match d with
  | .out a => x a
  | .gate op a b tail =>
    tail.eval (extend x (if op then x a && x b else x a || x b))

def DAG.rename {A B : Type} {n : Nat} (d : DAG A n) (r : A → B) : DAG B n :=
  match d with
  | .out a => .out (r a)
  | .gate op a b tail => .gate op (r a) (r b) (tail.rename (Option.map r))

theorem evalRename {A B : Type} {n : Nat} (d : DAG A n) (r : A → B) (x : Word B) :
    (d.rename r).eval x = d.eval (x ∘ r) := by
  induction d generalizing B with
  | out a => rfl
  | gate op a b tail ih =>
    simp only [DAG.rename, DAG.eval, ih]
    congr 1
    funext u
    cases u <;> rfl

def withConst {A : Type} (x : Word A) : Word (Sum A Bool)
  | .inl a => x a
  | .inr b => b

/-- Restriction to a single component. Inactive flags are constants. -/
def sub (lab : E → Label K I) (i : Fin K) : Sum E Bool → Sum I Bool
  | .inr b => .inr b
  | .inl e => match lab e with
    | .fixed b => .inr b
    | .control j => .inr (decide (j.val ≤ i.val))
    | .flag j u => if j = i then .inl u else
        .inr (if j.val < i.val then z j u else y j u)

theorem pull {n : Nat} (lab : E → Label K I) (i : Fin K)
    (d : DAG (Sum E Bool) n) :
    ∃ f : DAG (Sum I Bool) n, ∀ x : Word I,
      f.eval (withConst x) = d.eval (withConst (view y z lab i x)) := by
  refine ⟨d.rename (sub y z lab i), ?_⟩
  intro x
  rw [evalRename]
  congr 1
  funext w
  cases w with
  | inr b => rfl
  | inl e =>
    cases he : lab e with
    | fixed b => simp [Function.comp, withConst, sub, he, view]
    | control j => simp [Function.comp, withConst, sub, he, view]
    | flag j u =>
      by_cases ji : j = i
      · subst j
        simp [Function.comp, withConst, sub, he, view, data]
      by_cases lt : j.val < i.val <;>
        simp [Function.comp, withConst, sub, he, view, data, ji, lt]

theorem push {n : Nat} (lab : E → Label K I) (i : Fin K)
    (rep : I → E) (good : ∀ u, lab (rep u) = .flag i u)
    (f : DAG (Sum I Bool) n) :
    ∃ d : DAG (Sum E Bool) n, ∀ x : Word I,
      d.eval (withConst (view y z lab i x)) = f.eval (withConst x) := by
  refine ⟨f.rename (Sum.map rep id), ?_⟩
  intro x
  rw [evalRename]
  congr 1
  funext w
  cases w with
  | inr b => rfl
  | inl u => simp [Function.comp, Sum.map, withConst, view, good, data]

#print axioms evalRename
#print axioms pull
#print axioms push

/-- Only integer divisions occur. The last inequality is the required
capacity with the denominator cleared. -/
theorem packing (v d : Nat) (pos : 0 < d) (large : 8*d ≤ v) :
    v/4 + v/(4*d)*d ≤ v/2 ∧
    v*(v-1)/2 ≤ 32*d*((v/4)*(v/(4*d))) := by
  have small := Nat.div_mul_le_self v (4*d)
  have bound : v < (v/(4*d)+1)*(4*d) :=
    (Nat.div_lt_iff_lt_mul (by omega : 0 < 4*d)).mp (Nat.lt_succ_self _)
  rw [Nat.add_mul, Nat.one_mul] at bound
  rw [← Nat.mul_assoc, Nat.mul_comm (v/(4*d)) 4, Nat.mul_assoc] at small bound
  constructor
  · omega
  · have left : v ≤ 8*(v/4) := by omega
    have right : v-1 ≤ 8*((v/(4*d))*d) := by omega
    have both := Nat.mul_le_mul left right
    have key : 8*(v/4)*(8*(v/(4*d)*d)) = 64*(d*(v/4*(v/(4*d)))) := by
      rw [show 64 = 8*8 from rfl]
      ac_rfl
    rw [key] at both
    rw [Nat.mul_assoc 32 d]
    omega

#print axioms packing

end OneEdge
