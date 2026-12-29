import Std

/- Budgeted deterministic tests may fail to return on some tables.
   A failed leaf also represents divergence between two probes. -/
namespace ControlTrace

abbrev Table (V A : Type) := V → A

inductive Test (V A B : Type) where
  | stuck
  | done (out : B)
  | read (v : V) (branch : A → Test V A B)

variable {V A B Name : Type}

-- Stop before probe d+1. Even a failure has an observed prefix.
def run (x : Table V A) : Nat → Test V A B → Option B × List V
  | _, .stuck => (none, [])
  | _, .done b => (some b, [])
  | 0, .read _ _ => (none, [])
  | d+1, .read v k =>
    let sub := run x d (k (x v))
    (sub.1, v :: sub.2)

def agree (x y : Table V A) (q : List V) := ∀ i ∈ q, x i = y i

theorem budget (x : Table V A) (d : Nat) (t : Test V A B) :
    (run x d t).2.length ≤ d := by
  induction d generalizing t with
  | zero => cases t <;> simp [run]
  | succ d ih =>
    cases t with
    | read v k => simpa [run] using ih (k (x v))
    | _ => simp [run]

-- Includes equality of the ordered lists of probes, with repetitions.
theorem replay (x y : Table V A) (d : Nat) (t : Test V A B)
    (h : agree x y (run x d t).2) : run y d t = run x d t := by
  induction d generalizing t with
  | zero => cases t <;> rfl
  | succ d ih =>
    cases t with
    | read v k =>
      have he : x v = y v := h v (by simp [run])
      have ht : agree x y (run x d (k (x v))).2 := by
        exact fun j hj => h j (by simp [run,hj])
      simp only [run, ← he, ih _ ht]
    | _ => rfl

def covered (legal : Table V A → Prop) (x : Table V A) (d : Nat) :=
  ∀ q : List V, q.length ≤ d → ∃ y, legal y ∧ agree x y q

-- Choose the completion *after* seeing the prefix. This includes a
-- prefix that would exceed budget or never produce its next action.
theorem inheritRun {legal : Table V A → Prop} {x : Table V A} {d : Nat}
    (cover : covered legal x d) (t : Test V A B) :
    ∃ y, legal y ∧ run y d t = run x d t := by
  obtain ⟨y,hy,hxy⟩ := cover _ (budget x d t)
  exact ⟨y,hy,replay x y d t hxy⟩

theorem forcedReturn {legal : Table V A → Prop} {x : Table V A} {d : Nat}
    (cover : covered legal x d) (t : Test V A B)
    (halts : ∀ y, legal y → (run y d t).1 ≠ none) :
    (run x d t).1 ≠ none := by
  obtain ⟨y,hy,he⟩ := inheritRun cover t
  rw [← he]
  exact halts y hy

-- A successful test returns the proposed colour. A rejection or
-- undefined decoder is represented by a missing result.
variable (tests : Name → Test V A Bool) (d : Nat)

def reads (x : Table V A) (name : Name) := (run x d (tests name)).2

def accepts (x : Table V A) (name : Name) := (run x d (tests name)).1 ≠ none

theorem sees {x : Table V A} {sink : V} (name : Name)
    (promise : Table V A → Bool → Prop)
    (sound : ∀ y b, promise y b → accepts tests d y name →
      (run y d (tests name)).1 = some b)
    (red : covered (fun y => promise y true) x d)
    (blue : ∀ q : List V, q.length ≤ d → sink ∉ q →
      ∃ y, promise y false ∧ agree x y q)
    (acc : accepts tests d x name) :
    sink ∈ reads tests d x name := by
  apply Classical.byContradiction
  intro miss
  obtain ⟨y,hy,ey⟩ := inheritRun red (tests name)
  obtain ⟨z,hz,agr⟩ := blue _ (budget x d (tests name)) miss
  have ez := replay x z d (tests name) agr
  have er := sound y true hy (by unfold accepts; rw [ey]; exact acc)
  have eb := sound z false hz (by unfold accepts; rw [ez]; exact acc)
  rw [ey] at er
  rw [ez,er] at eb
  contradiction

theorem collision {x y joint : Table V A} {a b : Name}
    (ax : accepts tests d x a) (ay : accepts tests d y b)
    (left : agree x joint (reads tests d x a)) (right : agree y joint (reads tests d y b))
    (atMost : ∀ i j, accepts tests d joint i → accepts tests d joint j → i = j) :
    a = b ∧ reads tests d x a = reads tests d y b := by
  have ex := replay x joint d (tests a) left
  have ey := replay y joint d (tests b) right
  have e := atMost a b (by unfold accepts; rw [ex]; exact ax)
    (by unfold accepts; rw [ey]; exact ay)
  subst b
  exact ⟨rfl,congrArg Prod.snd (ex.symm.trans ey)⟩

-- Two controls share a deletion. Only on that deletion do we require
-- uniqueness. The two controls may have chosen unrelated names.
theorem oneHit {x y joint : Table V A} {a b : Name} {t r u : V}
    (ax : accepts tests d x a) (ay : accepts tests d y b) (seen : t ∈ reads tests d x a)
    (left : ∀ v, v ≠ r → v ≠ u → x v = joint v)
    (right : ∀ v, v ≠ t → v ≠ u → y v = joint v)
    (atMost : ∀ i j, accepts tests d joint i → accepts tests d joint j → i = j) :
    r ∈ reads tests d x a ∨ u ∈ reads tests d x a ∨
    t ∈ reads tests d y b ∨ u ∈ reads tests d y b := by
  apply Classical.byContradiction
  intro hm
  have l : agree x joint (reads tests d x a) :=
    fun v hv => left v (fun e => hm (.inl (e ▸ hv)))
      (fun e => hm (.inr (.inl (e ▸ hv))))
  have h : agree y joint (reads tests d y b) :=
    fun v hv => right v (fun e => hm (.inr (.inr (.inl (e ▸ hv)))))
      (fun e => hm (.inr (.inr (.inr (e ▸ hv)))))
  have he := (collision tests d ax ay l h atMost).2
  exact hm (.inr (.inr (.inl (he ▸ seen))))

-- A whole deterministic experiment of bounded probe depth, including
-- checking all vertices of a finite target, has a finite view at Y.
private theorem boundedLength (xs : List (List Bool)) :
    ∃ n : Nat, ∀ x ∈ xs, x.length < n := by
  induction xs with
  | nil => exact ⟨0, by simp⟩
  | cons x xs ih =>
    obtain ⟨n,hn⟩ := ih
    refine ⟨max (x.length+1) n, ?_⟩
    intro y hy
    rcases List.mem_cons.mp hy with e | h
    · subst y; omega
    · exact Nat.lt_of_lt_of_le (hn y h) (Nat.le_max_right _ _)

theorem finiteView (Y : Table (List Bool) Bool) (limit : Nat) (t : Test (List Bool) Bool B) :
    ∃ r : Nat, ∀ Z, (∀ x : List Bool, x.length < r → Z x = Y x) →
      run Z limit t = run Y limit t := by
  obtain ⟨r,hr⟩ := boundedLength (run Y limit t).2
  refine ⟨r,fun Z hz => ?_⟩
  exact replay Y Z limit t (fun x hx => (hz x (hr x hx)).symm)

#print axioms finiteView
#print axioms budget
#print axioms replay
#print axioms inheritRun
#print axioms forcedReturn
#print axioms sees
#print axioms collision
#print axioms oneHit

end ControlTrace
