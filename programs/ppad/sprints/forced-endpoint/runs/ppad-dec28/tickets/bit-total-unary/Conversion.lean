import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Structural conversion, with no efficiency assumption on choosing the lists. -/
namespace TotalCube
open Finset Function
abbrev K := ZMod 2
abbrev Input (I : Type) := I → Bool
abbrev Fn (I : Type) := Input I → K
abbrev Mask (I : Type) := I → Bool → K

variable {I : Type} [Fintype I] [DecidableEq I]
variable {f g : Fn I} {s t h : ℕ}

def box (u : Mask I) (x : Input I) : K := ∏ i, u i (x i)

def cut (f : Fn I) (i : I) (b : Bool) : Fn I :=
  fun x => f (update x i b)

def pin (f : Fn I) (S : Finset I) (a : Input I) : Fn I :=
  fun x => f (fun i => if i ∈ S then a i else x i)

/-- Flat list cost with a free constant in the parity accounting only.
    Subtraction in K is XOR. No product of intermediate sums is allowed. -/
inductive Rep : Fn I → ℕ → Prop where
  | const (c : K) : Rep (fun _ => c) 0
  | atom (u : Mask I) : Rep (box u) 1
  | sub {f g : Fn I} {s t : ℕ} : Rep f s → Rep g t → Rep (f - g) (s+t)

lemma box_factor (u : Mask I) (x : Input I) (i : I) (b : Bool) :
    box u (update x i b) = u i b * ∏ j ∈ univ.erase i, u j (x j) := by
  unfold box
  rw [← mul_prod_erase _ _ (mem_univ i), update_self]
  congr 1
  refine prod_congr rfl fun j hj => ?_
  rw [update_of_ne (mem_erase.mp hj).1]

lemma mask_factor (u : Mask I) (x : Input I) (i : I) (v : Bool → K) :
    box (update u i v) x = v (x i) * ∏ j ∈ univ.erase i, u j (x j) := by
  unfold box
  rw [← mul_prod_erase _ _ (mem_univ i), update_self]
  congr 1
  refine prod_congr rfl fun j hj => ?_
  rw [update_of_ne (mem_erase.mp hj).1]

lemma atom_cut (u : Mask I) (i : I) (b : Bool) : Rep (cut (box u) i b) 1 := by
  have e : cut (box u) i b = box (update u i (fun _ => u i b)) := by
    funext x
    rw [cut, box_factor, mask_factor]
  rw [e]
  exact .atom _

lemma atom_change (u : Mask I) (i : I) (b : Bool) :
    Rep (box u - cut (box u) i b) 1 := by
  have e : box u - cut (box u) i b = box (update u i (fun a => u i a - u i b)) := by
    funext x
    rw [Pi.sub_apply, cut, box_factor, mask_factor, sub_mul]
    congr 1
    exact (mul_prod_erase _ (fun j => u j (x j)) (mem_univ i)).symm
  rw [e]
  exact .atom _

lemma atom_zero (u : Mask I) (i : I) (b : Bool) (e : u i b = 0) :
    Rep (cut (box u) i b) 0 := by
  have z : cut (box u) i b = fun _ => 0 := by
    funext x
    rw [cut, box_factor, e, zero_mul]
  rw [z]
  exact .const _

lemma bit_pair : ∀ a b : K, a ≠ b → a = 0 ∨ b = 0 := by decide

/-- If the two fixed values have list lengths a and b, the change can
    be paid for out of the total savings on the two branches. -/
theorem split_cost (rep : Rep f s) (i : I) :
    ∃ a b c : ℕ, a ≤ s ∧ b ≤ s ∧ a+b+c ≤ 2*s ∧
      Rep (cut f i false) a ∧ Rep (cut f i true) b ∧ ∀ e, Rep (f - cut f i e) c := by
  induction rep with
  | const z =>
    refine ⟨0, 0, 0, by decide, by decide, by decide, .const z, .const z, ?_⟩
    intro e
    change Rep ((fun _ : Input I => z) - (fun _ => z)) 0
    rw [sub_self]
    exact .const 0
  | atom u =>
    by_cases he : u i false = u i true
    · refine ⟨1, 1, 0, by decide, by decide, by decide, atom_cut _ _ _, atom_cut _ _ _, ?_⟩
      intro e
      have eq : box u = cut (box u) i e := by
        funext x
        rw [cut, box_factor, box, ← mul_prod_erase univ _ (mem_univ i)]
        congr 1
        cases x i <;> cases e <;> simp [he]
      rw [← eq, sub_self]
      exact .const 0
    · rcases bit_pair _ _ he with z | z
      · exact ⟨0, 1, 1, by decide, by decide, by decide, atom_zero _ _ _ z,
          atom_cut _ _ _, atom_change _ _⟩
      · exact ⟨1, 0, 1, by decide, by decide, by decide, atom_cut _ _ _,
          atom_zero _ _ _ z, atom_change _ _⟩
  | @sub f g s t _ _ ih jh =>
    obtain ⟨a,b,c,ha,hb,hc,p,q,r⟩ := ih
    obtain ⟨x,y,z,hx,hy,hz,l,m,n⟩ := jh
    refine ⟨a+x, b+y, c+z, by omega, by omega, by omega, .sub p l, .sub q m, ?_⟩
    intro e
    change Rep (f - g - (cut f i e - cut g i e)) _
    rw [sub_sub_sub_comm]
    exact .sub (r e) (n e)

omit [Fintype I] in
lemma pin_insert {S : Finset I} {i : I} (a : Input I) :
    pin f (insert i S) a = pin (cut f i (a i)) S a := by
  funext x
  unfold pin cut
  congr 1
  funext j
  by_cases hji : j = i
  · subst j
    simp
  simp [hji, update_of_ne hji]

lemma Rep.cut_full (r : Rep f s) (i : I) (b : Bool) : Rep (cut f i b) s := by
  induction r with
  | const z => exact .const z
  | atom u => exact atom_cut u i b
  | sub _ _ p q => exact .sub p q

lemma Rep.pin_full (r : Rep f s) (S : Finset I) (a : Input I) : Rep (pin f S a) s := by
  induction S using Finset.induction_on generalizing f with
  | empty => simpa [pin] using r
  | @insert i S _ ih =>
    rw [pin_insert]
    exact ih (r.cut_full i (a i))

omit [DecidableEq I] in
lemma Rep.add (p : Rep f s) (q : Rep g t) : Rep (f+g) (s+t) := by
  have a := Rep.sub p (Rep.sub (Rep.const 0) q)
  change Rep (f - (0 - g)) (s+(0+t)) at a
  simpa using a

/-- Pin one coordinate at a time. Restriction of each change by earlier
    coordinates cannot make its list longer. -/
theorem telescope (S : Finset I) (a : Input I)
    (cheap : ∀ i ∈ S, ∃ k : ℕ, Rep (f - cut f i (a i)) k ∧ k*h ≤ s-1) :
    ∃ k : ℕ, Rep (f - pin f S a) k ∧ k*h ≤ S.card * (s-1) := by
  induction S using Finset.induction_on with
  | empty =>
    refine ⟨0, ?_, by simp⟩
    have eq : pin f ∅ a = f := by funext x; simp [pin]
    rw [eq, sub_self]
    exact .const 0
  | @insert i S hi ih =>
    obtain ⟨k, rk, hk⟩ := cheap i (mem_insert_self _ _)
    obtain ⟨l, rl, hl⟩ := ih fun j hj => cheap j (mem_insert_of_mem hj)
    refine ⟨l+k, ?_, ?_⟩
    · rw [pin_insert, ← sub_add_sub_cancel f (pin f S a) (pin (cut f i (a i)) S a)]
      exact rl.add (rk.pin_full S a)
    · rw [Nat.add_mul, card_insert_of_not_mem hi, Nat.add_mul, one_mul]
      exact Nat.add_le_add hl hk

/-- A minimum list pays for a certificate via the total savings on the
    individual branches, even if its products have both polarities. -/
theorem shrink (rep : Rep f s) (optimal : ∀ n, Rep f n → s ≤ n)
    (hs : 0 < s) (hp : 0 < h) (S : Finset I) (size : S.card ≤ h)
    (a : Input I) (z : K) (face : pin f S a = fun _ => z) :
    ∃ i ∈ S, ∃ b t, Rep (cut f i b) t ∧ 2*h*t + s ≤ 2*h*s := by
  by_contra bad
  have cheap : ∀ i ∈ S, ∃ k : ℕ, Rep (f - cut f i (a i)) k ∧ k*h ≤ s-1 := by
    intro i hi
    obtain ⟨x,y,k,_,_,hk,p,q,r⟩ := split_cost rep i
    have hx : 2*h*s < 2*h*x + s := lt_of_not_ge fun hh =>
      bad ⟨i, hi, false, x, p, hh⟩
    have hy : 2*h*s < 2*h*y + s := lt_of_not_ge fun hh =>
      bad ⟨i, hi, true, y, q, hh⟩
    have hh : k*h < s := by
      linarith only [hx, hy, Nat.mul_le_mul_left (2*h) hk]
    exact ⟨k,r _,by omega⟩
  obtain ⟨k,r,hk⟩ := telescope S a cheap
  have sk : s ≤ k + 0 := optimal _ (r.add (show Rep (pin f S a) 0 by rw [face]; exact .const z) |>
    fun h' => (sub_add_cancel f (pin f S a)) ▸ h')
  have smaller : k*h < s*h := calc
    k*h ≤ S.card * (s-1) := hk
    _ ≤ h * (s-1) := Nat.mul_le_mul_right _ size
    _ < h*s := Nat.mul_lt_mul_of_pos_left (by omega) hp
    _ = s*h := Nat.mul_comm _ _
  exact (not_le_of_gt smaller) (Nat.mul_le_mul_right h (by omega))

/-- Reachable restrictions and their still unassigned coordinates. -/
inductive Reach (root : Fn I) : Fn I → Finset I → Prop where
  | start : Reach root root univ
  | step {f U} {i : I} : Reach root f U → i ∈ U → (b : Bool) →
      Reach root (cut f i b) (U.erase i)

def Short (root : Fn I) (h : ℕ) :=
  ∀ f U, Reach root f U → ∃ S ⊆ U, S.card ≤ h ∧ ∃ a z, pin f S a = fun _ => z

/-- A tree partition using at most the given number of leaves. Each
    branch label records the value pinned in that subtree. -/
inductive Tree : Fn I → ℕ → Prop where
  | leaf {n} (z : K) : 0 < n → Tree (fun _ => z) n
  | split {f : Fn I} {m n k} (i : I) (b : Bool) :
      Tree (cut f i b) m → Tree (cut f i (!b)) n → m + n ≤ k → Tree f k

omit [DecidableEq I] in
lemma Rep.zero (r : Rep f 0) : ∃ z, f = fun _ => z := by
  suffices ∀ k, Rep f k → k = 0 → ∃ z, f = fun _ => z from this _ r rfl
  clear r
  intro k p
  induction p with
  | const z => exact fun _ => ⟨z,rfl⟩
  | atom => omega
  | sub _ _ l r =>
    intro eq
    obtain ⟨x,hx⟩ := l (by omega)
    obtain ⟨y,hy⟩ := r (by omega)
    rw [hx, hy]
    exact ⟨x-y,rfl⟩

lemma pay {q k : ℕ} (p : q^(k+1)*s < (q+1)^(k+1)) (drop : (q+1)*t ≤ q*s) :
    q^k*t < (q+1)^k := by
  by_contra! h
  have a := Nat.mul_le_mul_left (q^k) drop
  have b := Nat.mul_le_mul_right (q+1) h
  rw [pow_succ, pow_succ] at p
  linarith only [a,b,p]

lemma leaves (n k : ℕ) : n^k + n^(k+1) ≤ (n+1)^(k+1) := by
  calc
    _ = n^k*(n+1) := by rw [pow_succ]; ring
    _ ≤ (n+1)^k*(n+1) := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by omega) _)
    _ = _ := (pow_succ _ _).symm

/-- The count uses a global bound on the number of shrinking branches.
    The opposite branch spends one coordinate but no shrinkage budget. -/
theorem convert {root : Fn I} (cert : Short root h) (hp : 0 < h)
    {U : Finset I} (reach : Reach root f U) (r : Rep f s) {k : ℕ}
    (budget : (2*h-1)^k*s < (2*h)^k) :
    Tree f ((U.card+1)^k) := by
  classical
  induction U using Finset.strongInductionOn generalizing f s k with
  | _ U ih =>
    have ex : ∃ t, Rep f t := ⟨s, r⟩
    let t := Nat.find ex
    have opt : Rep f t := Nat.find_spec ex
    have best : ∀ n, Rep f n → t ≤ n := fun _ hn => Nat.find_min' ex hn
    by_cases ht : t = 0
    · rw [ht] at opt
      obtain ⟨z,ez⟩ := opt.zero
      rw [ez]
      exact .leaf z (Nat.pow_pos (by omega))
    have money := lt_of_le_of_lt (Nat.mul_le_mul_left ((2*h-1)^k) (best s r)) budget
    cases k with
    | zero => simp at money; omega
    | succ k =>
      obtain ⟨S,hS,size,a,z,eq⟩ := cert f U reach
      obtain ⟨i,hi,b,w,p,hw⟩ := shrink opt best (by omega) hp S size a z eq
      have hU := hS hi
      have left : (2*h-1)^k*w < (2*h)^k := by
        have ne : 2*h-1+1 = 2*h := by omega
        have drop : (2*h-1+1)*w ≤ (2*h-1)*t := by
          rw [ne, Nat.sub_mul, one_mul]
          omega
        have rem := pay (q := 2*h-1) (k := k) (s := t) (t := w) (by rwa [ne]) drop
        rwa [ne] at rem
      refine Tree.split i b (ih (U.erase i) (erase_ssubset hU) (.step reach hU b) p left)
        (ih (U.erase i) (erase_ssubset hU) (.step reach hU (!b)) (opt.cut_full i (!b)) money) ?_
      have pos := card_pos.mpr ⟨i,hU⟩
      rw [card_erase_of_mem hU, Nat.sub_add_cancel pos]
      exact leaves _ _

lemma halving (q : ℕ) (pos : 0 < q) : 2*q^q ≤ (q+1)^q := by
  have aux (k : ℕ) : (q+k)*q^k ≤ q*(q+1)^k := by
    induction k with
    | zero => simp
    | succ k ih =>
      calc
        _ ≤ (q+k)*q^k*(q+1) := by
          rw [pow_succ]
          linarith only [Nat.zero_le (k*q^k)]
        _ ≤ q*(q+1)^k*(q+1) := Nat.mul_le_mul_right _ ih
        _ = _ := by rw [pow_succ, mul_assoc]
  apply Nat.le_of_mul_le_mul_left _ pos
  convert aux q using 1
  ring

lemma enough {l q : ℕ} (pos : 0 < q) (small : s < 2^l) :
    q^(q*l)*s < (q+1)^(q*l) := by
  calc
    _ < q^(q*l)*2^l := Nat.mul_lt_mul_of_pos_left small (Nat.pow_pos pos)
    _ = (2*q^q)^l := by rw [mul_pow, pow_mul, mul_comm]
    _ ≤ ((q+1)^q)^l := Nat.pow_le_pow_left (halving q pos) _
    _ = _ := (pow_mul _ _ _).symm

/-- Explicit positive list in the literal basis. -/
abbrev Pattern (I : Type) := I → Bool → Prop
open Classical in
noncomputable def lit (p : Pattern I) (x : Input I) : ℕ :=
  if ∀ i, p i (x i) then 1 else 0

def tag (i : I) (b : Bool) (p : Pattern I) : Pattern I :=
  fun j v => p j v ∧ (j = i → v = b)

omit [DecidableEq I] in
lemma tagSum (i : I) (b : Bool) (ps : List (Pattern I)) (x : Input I) :
    ((ps.map (tag i b)).map (fun p => lit p x)).sum =
      if x i = b then (ps.map (fun p => lit p x)).sum else 0 := by
  classical
  have one (p : Pattern I) : lit (tag i b p) x = if x i = b then lit p x else 0 := by
    have eq : (∀ j, tag i b p j (x j)) ↔ (∀ j, p j (x j)) ∧ x i = b := by
      constructor
      · intro a; exact ⟨fun j => (a j).1, (a i).2 rfl⟩
      · rintro ⟨a,hx⟩ j
        exact ⟨a j, fun e => e.symm ▸ hx⟩
    unfold lit
    rw [if_congr eq rfl rfl]
    by_cases h : x i = b <;> simp [h]
  induction ps with
  | nil => simp
  | cons p ps ih =>
    simp only [List.map_cons, List.sum_cons, ih, one]
    split <;> simp

theorem Tree.list (tr : Tree f t) :
    ∃ ps : List (Pattern I), ps.length ≤ t ∧
      ∀ x, (ps.map (fun p => lit p x)).sum = (f x).val := by
  induction tr with
  | @leaf n z hn =>
    have b : z = 0 ∨ z = 1 := (show ∀ v : K, v = 0 ∨ v = 1 by decide) z
    rcases b with h | h
    · exact ⟨[], Nat.zero_le _, fun x => by simp [h]⟩
    · exact ⟨[fun _ _ => True], hn, fun x => by simp [lit, h]; decide⟩
  | @split f m n k i b _ _ sz left right =>
    obtain ⟨p,pl,pe⟩ := left
    obtain ⟨q,ql,qe⟩ := right
    refine ⟨p.map (tag i b) ++ q.map (tag i (!b)), ?_, ?_⟩
    · simp only [List.length_append, List.length_map]
      omega
    intro x
    rw [List.map_append, List.sum_append, tagSum, tagSum, pe, qe]
    by_cases e : x i = b
    · subst b
      simp [cut]
    · have a : x i = !b := by cases hx : x i <;> cases b <;> simp [hx] at e ⊢
      simp [e, ← a, cut]

/-- For s < 2^l, at most (n+1)^((2h-1)l) positive, unit cubes suffice. -/
theorem positive {l : ℕ} (r : Rep f s) (cert : Short f h) (hp : 0 < h)
    (small : s < 2^l) :
    ∃ ps : List (Pattern I), ps.length ≤ (Fintype.card I + 1)^((2*h-1)*l) ∧
      ∀ x, (ps.map (fun p => lit p x)).sum = (f x).val := by
  have money := enough (q := 2*h-1) (by omega) small
  rw [Nat.sub_add_cancel (show 1 ≤ 2*h by omega)] at money
  exact (convert cert hp .start r money).list

#print axioms split_cost
#print axioms shrink
#print axioms convert
#print axioms positive

end TotalCube
