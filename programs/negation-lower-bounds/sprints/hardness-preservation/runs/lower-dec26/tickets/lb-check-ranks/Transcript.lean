import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators

open Finset

namespace SharedRank

abbrev Color (M K : ℕ) := Fin M → Fin K
abbrev Source (M : ℕ) := Sum (Fin M) Bool
abbrev Wires (A : Type) := ℕ → A

structure Gate where
  a : ℕ
  b : ℕ
  high : Bool

-- Address 0 is the newest gate, all previous wires remain available.
def push {A : Type} (v : A) (w : Wires A) : Wires A
  | 0 => v
  | n+1 => w n

variable {M K : ℕ}

def level (x : Color M K) : Source M → ℕ
  | .inl i => (x i).val + 1
  | .inr false => 0
  | .inr true => K + 1

def right (g : Gate) (u v : ℕ) : Bool :=
  if g.high then decide (u < v) else decide (v < u)

def choose (x : Color M K) (g : Gate) (w : Wires (Source M)) : Source M :=
  if right g (level x (w g.a)) (level x (w g.b)) then w g.b else w g.a

def pairs (x : Color M K) :
    List Gate → Wires (Source M) → List (Source M × Source M)
  | [], _ => []
  | g :: gs, w => (w g.a, w g.b) :: pairs x gs (push (choose x g w) w)

def code (x : Color M K) : (gs : List Gate) → Wires (Source M) →
    Fin gs.length → Bool × Bool
  | [], _ => Fin.elim0
  | g :: gs, w => Fin.cons
      (right g (level x (w g.a)) (level x (w g.b)),
       decide (level x (w g.a) = level x (w g.b)))
      (code x gs (push (choose x g w) w))

/-- For each recorded tie, all assignments giving this same code obey
the same equality on the original source labels. -/
theorem replay (x y : Color M K) (gs : List Gate) (w : Wires (Source M))
    (eq : code x gs w = code y gs w) {a b : Source M}
    (hit : (a,b) ∈ pairs x gs w) (tie : level x a = level x b) :
    level y a = level y b := by
  induction gs generalizing w with
  | nil => simp [pairs] at hit
  | cons g gs ih =>
    have head := congrFun eq (0 : Fin (gs.length + 1))
    simp only [code, Fin.cons_zero, Prod.mk.injEq] at head
    have out : choose x g w = choose y g w := by simp only [choose, head.1]
    have tail : code x gs (push (choose x g w) w) =
        code y gs (push (choose x g w) w) := by
      funext i
      have he := congrFun eq i.succ
      simp only [code, Fin.cons_succ, ← out] at he
      exact he
    simp only [pairs, List.mem_cons, Prod.mk.injEq] at hit
    rcases hit with ⟨rfl, rfl⟩ | rest
    · have h := head.2
      simpa [tie] using h.symm
    · exact ih _ tail rest

def Mark (x : Color M K) (ps : List (Source M × Source M)) (i : Fin M) : Prop :=
  ∃ j, j ≠ i ∧ x i = x j ∧
    ((Sum.inl i, Sum.inl j) ∈ ps ∨ (Sum.inl j, Sum.inl i) ∈ ps)

open scoped Classical

noncomputable def marked (x : Color M K) (gs : List Gate) (w : Wires (Source M)) :=
  univ.filter (Mark x (pairs x gs w))

theorem partner (x : Color M K) (gs : List Gate) (w : Wires (Source M))
    (i : Fin M) (hi : i ∈ marked x gs w) :
    ∃ j, j ≠ i ∧ ∀ y : Color M K, code x gs w = code y gs w → y i = y j := by
  obtain ⟨j, ne, same, hp⟩ := (mem_filter.mp hi).2
  refine ⟨j, ne, ?_⟩
  intro y h
  rcases hp with h1 | h2
  · exact Fin.ext (Nat.add_right_cancel (replay x y gs w h h1 (by simp [level, same])))
  · exact Fin.ext (Nat.add_right_cancel (replay x y gs w h h2 (by simp [level, same])).symm)

/-- Input columns across one set X of rank assignments. Every marked
column has multiplicity at least two. This needs no forest selection. -/
theorem columns (X : Finset (Color M K)) (T : Finset (Fin M))
    (many : M ≤ 2*T.card) (pos : 0 < K)
    (mate : ∀ i ∈ T, ∃ j, j ≠ i ∧ ∀ y ∈ X, y i = y j) :
    X.card ≤ K^(M-(M+3)/4) := by
  let c (i : Fin M) (x : ↥X) := x.val i
  let U := univ.image c
  have allSum : M = ∑ u ∈ U, (univ.filter (fun i => c i = u)).card := by
    simpa using card_eq_sum_card_fiberwise (f := c) (s := univ) (t := U)
      (fun i hi => mem_image_of_mem _ hi)
  have subSum : T.card = ∑ u ∈ U, (T.filter (fun i => c i = u)).card :=
    card_eq_sum_card_fiberwise (fun i _ => mem_image_of_mem c (mem_univ i))
  have step (u) (hu : u ∈ U) :
      2 + (T.filter (fun i => c i = u)).card ≤
      2 * (univ.filter (fun i => c i = u)).card := by
    have le := card_le_card (filter_subset_filter (fun i => c i = u) (subset_univ T))
    by_cases used : (T.filter (fun i => c i = u)).Nonempty
    · obtain ⟨i, hi⟩ := used
      obtain ⟨it, eq⟩ := mem_filter.mp hi
      obtain ⟨j, ne, same⟩ := mate i it
      have eq' : c j = u := by
        rw [← eq]
        funext x
        exact (same x.val x.property).symm
      have two : 1 < (univ.filter (fun i => c i = u)).card :=
        one_lt_card.mpr ⟨j, mem_filter.mpr ⟨mem_univ _, eq'⟩,
          i, mem_filter.mpr ⟨mem_univ _, eq⟩, ne⟩
      omega
    · obtain ⟨i, hi, eq⟩ := mem_image.mp hu
      have one : 0 < (univ.filter (fun i => c i = u)).card :=
        card_pos.mpr ⟨i, mem_filter.mpr ⟨hi, eq⟩⟩
      have zero := not_nonempty_iff_eq_empty.mp used
      rw [zero, card_empty]
      omega
  simp only [Nat.two_mul] at step
  have tot := sum_le_sum step
  simp [sum_add_distrib, ← subSum, ← allSum] at tot
  let save (x : ↥X) (u : ↥U) := u.val x
  have inj : Function.Injective save := by
    intro x y eq
    apply Subtype.ext
    funext i
    exact congrFun eq ⟨c i, mem_image_of_mem c (mem_univ i)⟩
  have le : X.card ≤ K^U.card := by
    simpa [Fintype.card_fun] using Fintype.card_le_of_injective save inj
  exact le.trans (Nat.pow_le_pow_right pos (by omega))

noncomputable def bad (K : ℕ) (gs : List Gate) (w : Wires (Source M)) :=
  univ.filter (fun x : Color M K => M ≤ 2 * (marked x gs w).card)

/-- Count bad assignments, with the real exponent rounded up to an
integer number of rank coordinates. -/
theorem badCount (pos : 0 < K) (gs : List Gate) (w : Wires (Source M)) :
    (bad K gs w).card ≤ 2^(2*gs.length) * K^(M-(M+3)/4) := by
  let R := Fin gs.length → Bool × Bool
  let enc := fun x : Color M K => code x gs w
  let X (r : R) := (bad K gs w).filter (fun x => enc x = r)
  have one (r : R) (_hr : r ∈ univ) : (X r).card ≤ K^(M-(M+3)/4) := by
    by_cases nonempty : (X r).Nonempty
    · obtain ⟨x, hx⟩ := nonempty
      obtain ⟨hb, hr⟩ := mem_filter.mp hx
      apply columns _ (marked x gs w) (mem_filter.mp hb).2 pos
      intro i hi
      obtain ⟨j, ne, same⟩ := partner x gs w i hi
      exact ⟨j, ne, fun y hy => same y (hr.trans (mem_filter.mp hy).2.symm)⟩
    · simp [not_nonempty_iff_eq_empty.mp nonempty]
  have total : (bad K gs w).card = ∑ r : R, (X r).card :=
    card_eq_sum_card_fiberwise (f := enc) (fun _ _ => mem_univ _)
  rw [total]
  apply (sum_le_sum one).trans
  simp [R, Fintype.card_fun, pow_mul, Fintype.card_prod]

-- This is 2 raised to one plus the ceiling of 8s/M when M is positive.
def palette (m s : ℕ) := 2^(1+(8*s+m-1)/m)

theorem strictBudget (hm : 0 < M) (s : ℕ) :
    2^(2*s) < (palette M s)^((M+3)/4) := by
  let L := 1+(8*s+M-1)/M
  have h : 8*s + M ≤ L*M := by
    apply Nat.le_of_pred_lt
    apply (Nat.div_lt_iff_lt_mul hm).mp
    rw [Nat.pred_eq_sub_one]
    unfold L
    omega
  have q := Nat.mul_le_mul_left L (show M ≤ (M+3)/4 * 4 by omega)
  rw [← Nat.mul_assoc] at q
  change 2^(2*s) < (2^L)^((M+3)/4)
  rw [← Nat.pow_mul]
  apply Nat.pow_lt_pow_right (by decide : 1 < 2)
  omega

theorem lightRecord (hm : 0 < M) (gs : List Gate) (w : Wires (Source M))
    (hk : K = palette M gs.length) :
    ∃ x : Color M K, 2*(marked x gs w).card < M := by
  have kp : 0 < K := by rw [hk]; exact Nat.pow_pos (by decide)
  have lt := strictBudget hm gs.length
  rw [← hk] at lt
  have strict := (badCount kp gs w).trans_lt
    (Nat.mul_lt_mul_of_pos_right lt (Nat.pow_pos (n := M-(M+3)/4) kp))
  rw [← Nat.pow_add, show (M+3)/4 + (M-(M+3)/4) = M by omega] at strict
  by_contra! contra
  have full : bad K gs w = univ := by
    ext x
    simp [bad, contra x]
  rw [full] at strict
  simp [Color, Fintype.card_fun] at strict

noncomputable def free (x : Color M K) (gs : List Gate) (w : Wires (Source M))
    (r : Fin K) := (univ \ marked x gs w).filter (fun i => x i = r)

theorem largeClass (x : Color M K) (gs : List Gate) (w : Wires (Source M))
    (light : 2*(marked x gs w).card < M) (kp : 0 < K) :
    ∃ r, M ≤ 2*K*(free x gs w r).card := by
  have tot : (univ \ marked x gs w).card = ∑ r, (free x gs w r).card :=
    card_eq_sum_card_fiberwise (f := x) (fun _ _ => mem_univ _)
  have split : (univ \ marked x gs w).card + (marked x gs w).card = M := by
    simpa using card_sdiff_add_card_eq_card (subset_univ (marked x gs w))
  by_contra! none
  have one (r : Fin K) (_ : r ∈ univ) : (free x gs w r).card ≤ M/(2*K) := by
    apply (Nat.le_div_iff_mul_le (by omega : 0 < 2*K)).mpr
    rw [Nat.mul_comm]
    exact (none r).le
  have le := tot.le.trans (sum_le_sum one)
  simp at le
  have h := Nat.div_mul_le_self M (2*K)
  rw [Nat.mul_comm, Nat.mul_assoc] at h
  omega

-- Every completion reads the same free set. All other inputs are fixed
-- by whether they are strictly above the chosen rank.
def value (x : Color M K) (r : Fin K) (T : Finset (Fin M))
    (z : Fin M → Bool) : Source M → Bool
  | .inr b => b
  | .inl i => if x i = r ∧ i ∉ T then z i else decide (r.val < (x i).val)

theorem below (x : Color M K) (r : Fin K) (T : Finset (Fin M))
    (z : Fin M → Bool) (a : Source M) (h : level x a < r.val + 1) :
    value x r T z a = false := by
  cases a with
  | inr b =>
    cases b <;> simp [value, level] at *
    omega
  | inl i =>
    simp only [level] at h
    have ne : x i ≠ r := by omega
    have nh : ¬ r.val < (x i).val := by omega
    simp [value, ne, nh]

theorem above (x : Color M K) (r : Fin K) (T : Finset (Fin M))
    (z : Fin M → Bool) (a : Source M) (h : r.val + 1 < level x a) :
    value x r T z a = true := by
  cases a with
  | inr b => cases b <;> simp [value, level] at *
  | inl i =>
    simp only [level] at h
    have ne : x i ≠ r := by omega
    have yes : r.val < (x i).val := by omega
    simp [value, ne, yes]

theorem agree (x : Color M K) (r : Fin K) (T : Finset (Fin M))
    (z : Fin M → Bool) (ps : List (Source M × Source M))
    (cover : ∀ i, Mark x ps i → i ∈ T) {a b : Source M}
    (hit : (a,b) ∈ ps) (eq : level x a = level x b) :
    value x r T z a = value x r T z b := by
  rcases a with i | (_ | _) <;> rcases b with j | (_ | _) <;>
    simp only [level] at eq <;> try rfl
  · have colors : x i = x j := Fin.ext (Nat.add_right_cancel eq)
    by_cases same : i = j
    · rw [same]
    have ti := cover i ⟨j, Ne.symm same, colors, Or.inl hit⟩
    have tj := cover j ⟨i, same, colors.symm, Or.inr hit⟩
    simp [value, ti, tj, colors]
  all_goals omega

def gate (g : Gate) (a b : Bool) := if g.high then a || b else a && b

theorem oneStep (x : Color M K) (r : Fin K) (T : Finset (Fin M))
    (z : Fin M → Bool) (g : Gate) (w : Wires (Source M))
    (eq : level x (w g.a) = level x (w g.b) →
          value x r T z (w g.a) = value x r T z (w g.b)) :
    gate g (value x r T z (w g.a)) (value x r T z (w g.b)) =
    value x r T z (choose x g w) := by
  rcases Nat.lt_trichotomy (level x (w g.a)) (level x (w g.b)) with lt | tie | gt
  · have split : level x (w g.a) < r.val+1 ∨ r.val+1 < level x (w g.b) := by omega
    rcases split with h | h
    · cases hi : g.high <;>
        simp [gate, choose, right, hi, lt, Nat.not_lt_of_ge lt.le, below x r T z _ h]
    · cases hi : g.high <;>
        simp [gate, choose, right, hi, lt, Nat.not_lt_of_ge lt.le, above x r T z _ h]
  · cases hi : g.high <;> simp [gate, choose, right, hi, tie, eq tie]
  · have split : level x (w g.b) < r.val+1 ∨ r.val+1 < level x (w g.a) := by omega
    rcases split with h | h
    · cases hi : g.high <;>
        simp [gate, choose, right, hi, gt, Nat.not_lt_of_ge gt.le, below x r T z _ h]
    · cases hi : g.high <;>
        simp [gate, choose, right, hi, gt, Nat.not_lt_of_ge gt.le, above x r T z _ h]

-- Both evaluations return the final wire array, including every gate.
def eval : List Gate → Wires Bool → Wires Bool
  | [], w => w
  | g :: gs, w => eval gs (push (gate g (w g.a) (w g.b)) w)

def winners (x : Color M K) : List Gate → Wires (Source M) → Wires (Source M)
  | [], w => w
  | g :: gs, w => winners x gs (push (choose x g w) w)

theorem simulate (x : Color M K) (r : Fin K) (T : Finset (Fin M))
    (z : Fin M → Bool) (gs : List Gate) (w : Wires (Source M))
    (cover : ∀ i, Mark x (pairs x gs w) i → i ∈ T) :
    eval gs (value x r T z ∘ w) = value x r T z ∘ winners x gs w := by
  induction gs generalizing w with
  | nil => rfl
  | cons g gs ih =>
    let next := push (choose x g w) w
    have localEq := oneStep x r T z g w
      (agree x r T z (pairs x (g :: gs) w) cover (by simp [pairs]))
    have pushEq : push (gate g (value x r T z (w g.a)) (value x r T z (w g.b)))
        (value x r T z ∘ w) = value x r T z ∘ next := by
      rw [localEq]
      funext i
      cases i <;> rfl
    have tail : ∀ i, Mark x (pairs x gs next) i → i ∈ T := by
      intro i hi
      apply cover
      obtain ⟨j, ne, same, hit⟩ := hi
      refine ⟨j, ne, same, ?_⟩
      rcases hit with h | h
      · exact Or.inl (List.mem_cons_of_mem _ h)
      · exact Or.inr (List.mem_cons_of_mem _ h)
    simp only [eval, winners, Function.comp_apply, pushEq]
    exact ih next tail

def readBit (F : Finset (Fin M)) (p z : Fin M → Bool) : Source M → Bool
  | .inl i => if i ∈ F then z i else p i
  | .inr b => b

/-- All gates, one partial assignment, a source chosen before completion
and the exact retained count. The initial wires are raw inputs or constants. -/
theorem simultaneous (hm : 0 < M) (gs : List Gate) (w : Wires (Source M)) :
    ∃ (F : Finset (Fin M)) (p : Fin M → Bool) (src : Wires (Source M)),
      M ≤ 2 * palette M gs.length * F.card ∧
      ∀ z, eval gs (readBit F p z ∘ w) = readBit F p z ∘ src := by
  obtain ⟨x, light⟩ := lightRecord hm gs w rfl
  obtain ⟨r, big⟩ := largeClass x gs w light (Nat.pow_pos (by decide))
  let p := fun i => decide (r.val < (x i).val)
  refine ⟨free x gs w r, p, winners x gs w, big, ?_⟩
  intro z
  have eq : readBit (free x gs w r) p z = value x r (marked x gs w) z := by
    funext a
    cases a with
    | inr b => rfl
    | inl i => simp [readBit, value, free, p, and_comm]
  rw [eq]
  exact simulate x r _ z gs w (fun i h => mem_filter.mpr ⟨mem_univ _, h⟩)

/-- Both inequalities of (1) after clearing positive denominators
and taking fourth powers. The sample space has K^M points. -/
theorem fourthPowers (hm : 0 < M) (gs : List Gate) (w : Wires (Source M))
    (hk : K = palette M gs.length) :
    (bad K gs w).card ^ 4 * K^M ≤ 2^(8*gs.length) * (K^M)^4 ∧
    2^(8*gs.length) * 2^M ≤ K^M := by
  have kp : 0 < K := by rw [hk]; exact Nat.pow_pos (by decide)
  constructor
  · calc
      _ ≤ (2^(2*gs.length)*K^(M-(M+3)/4))^4 * K^M :=
        Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (badCount kp gs w) 4)
      _ = 2^(8*gs.length) * K^((M-(M+3)/4)*4+M) := by
        rw [Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_assoc, ← Nat.pow_add,
          show 2*gs.length*4 = 8*gs.length by omega]
      _ ≤ _ := by
        rw [← Nat.pow_mul]
        exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right kp (by omega))
  · rw [← Nat.pow_add, hk, palette, ← Nat.pow_mul]
    apply Nat.pow_le_pow_right (by decide : 0 < 2)
    apply Nat.le_of_pred_lt
    apply (Nat.div_lt_iff_lt_mul hm).mp
    rw [Nat.pred_eq_sub_one]
    omega

#print axioms replay
#print axioms partner
#print axioms columns
#print axioms badCount
#print axioms strictBudget
#print axioms lightRecord
#print axioms largeClass
#print axioms below
#print axioms above
#print axioms agree
#print axioms oneStep
#print axioms simulate
#print axioms simultaneous
#print axioms fourthPowers

end SharedRank
