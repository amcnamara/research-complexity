import Std

/-!
An increasing rank that fixes a certifying word between comparable
points of equal rank bounds the depth of a bit-query decision tree.
No hypothesis that the word respects previous queries is used.
-/
namespace Completion

variable {I : Type}

abbrev X (I : Type) := I → Bool
def Below (u v : X I) := ∀ i, u i = true → v i = true
def Increasing (f : X I → Bool) :=
  ∀ u v, Below u v → f u = true → f v = true

structure Certificate (f : X I → Bool) (w : X I → X I) : Prop where
  correct : ∀ x, f (w x) = f x
  no : ∀ x, f x = false → Below x (w x)
  yes : ∀ x, f x = true → Below (w x) x

structure Stable (w : X I → X I) (r : X I → Nat) : Prop where
  inc : ∀ u v, Below u v → r u ≤ r v
  fixed : ∀ u v, Below u v → r u = r v → w u = w v

variable [DecidableEq I]

def pin (x : X I) (i : I) (b : Bool) : X I := fun j => if j = i then b else x j

/-- Leaves decide a constant on the interval. A split reads one free bit
and proves the residual bound on both closed child intervals. -/
inductive Reads (f : X I → Bool) : X I → X I → Nat → Prop
| leaf {u v : X I} {d : Nat} (b : Bool)
    (ok : ∀ x, Below u x → Below x v → f x = b) : Reads f u v d
| split {u v : X I} {d : Nat} (i : I) (hu : u i = false) (hv : v i = true)
    (lo : Reads f u (pin v i false) d)
    (hi : Reads f (pin u i true) v d) : Reads f u v (d+1)

variable {f : X I → Bool} {w : X I → X I} {r : X I → Nat}

omit [DecidableEq I] in
theorem conflict (mono : Increasing f) (c : Certificate f w)
    {u v : X I} (hu : f u = false) (hv : f v = true) :
    ∃ i, w u i = false ∧ w v i = true := by
  apply Classical.byContradiction
  intro bad
  have rev : Below (w v) (w u) := by
    intro i hi
    cases e : w u i with
    | false => exact False.elim (bad ⟨i, e, hi⟩)
    | true => rfl
  have contra := mono _ _ rev ((c.correct v).trans hv)
  rw [c.correct, hu] at contra
  contradiction

theorem tree (mono : Increasing f) (c : Certificate f w) (s : Stable w r)
    (d : Nat) (u v : X I) (uv : Below u v) (bound : r v ≤ r u + d) :
    Reads f u v d := by
  induction d generalizing u v with
  | zero =>
    have same := s.fixed u v uv (by have := s.inc _ _ uv; omega)
    have eq : f u = f v :=
      (c.correct u).symm.trans ((congrArg f same).trans (c.correct v))
    apply Reads.leaf (f u)
    intro x ux xv
    cases h : f u with
    | true => exact mono _ _ ux h
    | false =>
      cases hx : f x with
      | false => rfl
      | true =>
        have a := mono _ _ xv hx
        rw [← eq, h] at a
        contradiction
  | succ d ih =>
    cases hu : f u with
    | true =>
      exact Reads.leaf true (fun x ux _ => mono u x ux hu)
    | false =>
      cases hv : f v with
      | false =>
        apply Reads.leaf false
        intro x _ xv
        cases hx : f x with
        | false => rfl
        | true =>
          have a := mono _ _ xv hx
          rw [hv] at a
          contradiction
      | true =>
        obtain ⟨i, a, b⟩ := conflict mono c hu hv
        have ui : u i = false := by
          cases h : u i with
          | false => rfl
          | true => have := c.no _ hu i h; rw [a] at this; contradiction
        have vi : v i = true := c.yes _ hv i b
        have lower : Below u (pin v i false) := by
          intro j hj
          by_cases h : j = i
          · subst j; rw [ui] at hj; contradiction
          · simpa [pin, h] using uv j hj
        have upper : Below (pin u i true) v := by
          intro j hj
          by_cases h : j = i
          · exact h.symm ▸ vi
          · exact uv j (by simpa [pin, h] using hj)
        have down : Below (pin v i false) v := by
          intro j hj
          by_cases h : j = i
          · exact h.symm ▸ vi
          · simpa [pin, h] using hj
        have up : Below u (pin u i true) := by
          intro j hj
          by_cases h : j = i <;> simp [pin, h, hj]
        apply Reads.split i ui vi
        · have loss : r (pin v i false) < r v := by
            apply Nat.lt_of_le_of_ne (s.inc _ _ down)
            intro eq
            have same := s.fixed _ _ down eq
            have yes : f (pin v i false) = true := by
              rw [← c.correct, same, c.correct, hv]
            have bad := c.yes _ yes i (by rw [same]; exact b)
            simp [pin] at bad
          exact ih _ _ lower (by omega)
        · have loss : r u < r (pin u i true) := by
            apply Nat.lt_of_le_of_ne (s.inc _ _ up)
            intro eq
            have same := s.fixed _ _ up eq
            have no : f (pin u i true) = false := by
              rw [← c.correct, ← same, c.correct, hu]
            have bad := c.no _ no i (by simp [pin])
            rw [← same, a] at bad
            contradiction
          exact ih _ _ upper (by omega)

/-- Slot is the index of the chosen weight within its named band.
On comparable points with equal coarse rank, the band is fixed and
the word increases. Equal slots then imply equal words. -/
theorem bands (mono : Increasing f) (c : Certificate f w)
    (K d : Nat) (slot : X I → Nat)
    (rk : ∀ x, r x < K) (cap : ∀ x, slot x < d)
    (inc : ∀ u v, Below u v → r u ≤ r v)
    (within : ∀ u v, Below u v → r u = r v →
      slot u ≤ slot v ∧ (slot u = slot v → w u = w v)) :
    Reads f (fun _ => false) (fun _ => true) (K*d - 1) := by
  let R := fun x => r x * d + slot x
  have cross : ∀ u v, r u < r v → R u < R v := by
    intro u v h
    have a := Nat.mul_le_mul_right d (show r u + 1 ≤ r v from h)
    rw [Nat.succ_mul] at a
    dsimp [R]
    have := cap u
    omega
  have stab : Stable w R := by
    constructor
    · intro u v uv
      rcases Nat.lt_or_eq_of_le (inc _ _ uv) with lt | eq
      · exact Nat.le_of_lt (cross _ _ lt)
      · unfold R
        rw [eq]
        exact Nat.add_le_add_left (within _ _ uv eq).1 _
    · intro u v uv he
      rcases Nat.lt_or_eq_of_le (inc _ _ uv) with lt | eq
      · have := cross _ _ lt; omega
      · apply (within _ _ uv eq).2
        unfold R at he
        rw [eq] at he
        exact Nat.add_left_cancel he
  apply tree mono c stab
  · exact fun _ _ => rfl
  · let v : X I := fun _ => true
    have a := Nat.mul_le_mul_right d (show r v + 1 ≤ K from rk v)
    rw [Nat.succ_mul] at a
    have b := cap v
    change R v ≤ _
    unfold R
    omega

#print axioms conflict
#print axioms tree
#print axioms bands

/- A code for the pointwise chosen word can be completely hidden. Between
comparable points, reusing a code must reproduce the chosen word. -/
variable {code : X I → Nat}

omit [DecidableEq I] in
theorem palette (mono : Increasing f) (c : Certificate f w)
    (same : ∀ x y, Below x y → code x = code y → w x = w y)
    (v : X I) (top : f v = true)
    (p : List Nat) (x : X I) (xv : Below x v)
    (available : ∀ y, Below x y → Below y v → code y ∈ p)
    (todo : List I) (uniq : todo.Nodup)
    (free : ∀ i, i ∈ todo → x i = false ∧ v i = true)
    (critical : ∀ i, i ∈ todo → ∀ y, Below y v → f y = true → y i = true) :
    todo.length + 1 ≤ p.length := by
  classical
  generalize hp : p.length = n
  induction n generalizing p x todo with
  | zero =>
    have h := List.length_pos_of_mem (available x (fun i a => a) xv)
    omega
  | succ n ih =>
    by_cases nil : todo = []
    · simp [nil, hp]
    obtain ⟨j, hj⟩ := List.exists_mem_of_ne_nil _ nil
    have no : f x = false := by
      cases e : f x with
      | false => rfl
      | true =>
        have bad := critical _ hj x xv e
        rw [(free _ hj).1] at bad
        contradiction
    obtain ⟨i, a, b⟩ := conflict mono c no top
    let z := pin x i true
    have xz : Below x z := by
      intro k hk
      by_cases h : k = i <;> simp [z, pin, h, hk]
    have zv : Below z v := by
      intro k hk
      by_cases h : k = i
      · subst k; exact c.yes _ top i b
      · apply xv
        simpa [z, pin, h] using hk
    have smaller : (p.erase (code x)).length = n := by
      rw [List.length_erase_of_mem (available x (fun _ t => t) xv), hp]
      rfl
    have rest : ∀ y, Below z y → Below y v → code y ∈ p.erase (code x) := by
      intro y zy yv
      have xy : Below x y := fun k h => zy k (xz k h)
      have ne : code y ≠ code x := by
        intro eq
        have sw := same x y xy eq.symm
        have fy : f y = false := by rw [← c.correct, ← sw, c.correct, no]
        have bad := c.no _ fy i (zy _ (by simp [z, pin]))
        rw [← sw, a] at bad
        contradiction
      exact (List.mem_erase_of_ne ne).mpr (available _ xy yv)
    have kept : ∀ k, k ∈ todo.erase i → z k = false ∧ v k = true := by
      intro k hk
      have ne : k ≠ i := by
        intro he; subst k; exact uniq.not_mem_erase hk
      simpa [z, pin, ne] using free k (List.mem_of_mem_erase hk)
    have ht := ih _ _ zv rest _ (uniq.erase i) kept
      (fun k hk => critical k (List.mem_of_mem_erase hk)) smaller
    have h : todo.length - 1 ≤ (todo.erase i).length := List.le_length_erase
    omega

private theorem lex {a b i j d : Nat} (lt : a < b) (cap : i < d) :
    a*d+i < b*d+j := by
  have step := Nat.mul_le_mul_right d (show a + 1 ≤ b from lt)
  rw [Nat.succ_mul] at step
  omega

private theorem unpack {a b i j d : Nat} (ci : i < d) (cj : j < d)
    (eq : a*d+i = b*d+j) : a = b ∧ i = j := by
  have h : a = b := by
    rcases Nat.lt_trichotomy a b with ab | ab | ab
    · exact False.elim ((Nat.ne_of_lt (lex ab ci)) eq)
    · exact ab
    · exact False.elim ((Nat.ne_of_lt (lex ab cj)) eq.symm)
  subst b
  exact ⟨rfl, Nat.add_left_cancel eq⟩

/- The top input has a list of individually critical bits. A valid word
can be chosen privately in one of t slots at each point. Across comparable
points of equal rank the same slot and weight index force word equality. -/
omit [DecidableEq I] in
theorem slots (mono : Increasing f) (c : Certificate f w)
    (v : X I) (top : f v = true) (bits : List I) (uniq : bits.Nodup)
    (critical : ∀ i, i ∈ bits → ∀ y, Below y v → f y = true → y i = true)
    (K t d : Nat) (slot idx : X I → Nat)
    (rk : ∀ x, r x < K) (ts : ∀ x, slot x < t) (cap : ∀ x, idx x < d)
    (fixed : ∀ x y, Below x y → r x = r y → slot x = slot y →
      idx x = idx y → w x = w y) :
    bits.length + 1 ≤ K*t*d := by
  let enc := fun x => (r x * t + slot x) * d + idx x
  have same : ∀ x y, Below x y → enc x = enc y → w x = w y := by
    intro x y xy e
    obtain ⟨a, b⟩ := unpack (cap x) (cap y) e
    obtain ⟨g, h⟩ := unpack (ts x) (ts y) a
    exact fixed x y xy g h b
  have all : ∀ y, enc y ∈ List.range (K*t*d) := by
    intro y
    have h : r y * t + slot y < K*t := lex (j := 0) (rk y) (ts y)
    exact List.mem_range.mpr (lex (j := 0) h (cap y))
  have free : ∀ i, i ∈ bits → false = false ∧ v i = true :=
    fun i hi => ⟨rfl, critical i hi v (fun _ h => h) top⟩
  have size := palette mono c same v top _ (fun _ => false)
    (by intro i hi; contradiction) (fun y _ _ => all y) _ uniq free critical
  simpa using size

#print axioms palette
#print axioms slots

end Completion
