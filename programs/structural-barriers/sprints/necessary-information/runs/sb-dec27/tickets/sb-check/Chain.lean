import Std

/-! Finite implications in the deterministic chain review. No shared transcript. -/
namespace ChainCheck

/-- Once the public lists cover the masks, the reader can make the choice
    from the forwarded header and z alone. Values off the promise are free. -/
theorem relay {X Y Z I H K C M : Type}
    (L : X → I → Prop) (R : I → Z → Prop) (Q : Y → Z → Prop)
    (f : X → Y → Z → Bool) (α : X → C) (β : X → Y → M)
    (D₁ : C → Y → Z → Bool) (D₂ : M → Z → Bool)
    (cuts : ∀ x y z, (∃ i, L x i ∧ R i z) → Q y z →
      D₁ (α x) y z = f x y z ∧ D₂ (β x y) z = f x y z)
    (A : X → H) (rep : H → K → X)
    (same : ∀ x k, α (rep (A x) k) = α x)
    (cover : ∀ x i, L x i → ∃ k, L (rep (A x) k) i) :
    ∃ (B : H → Y → H × (K → M)) (D : H × (K → M) → Z → Bool),
      ∀ x y z, (∃ i, L x i ∧ R i z) → Q y z → D (B (A x) y) z = f x y z := by
  classical
  let P := fun x z => ∃ i, L x i ∧ R i z
  refine ⟨fun h y => (h, fun k => β (rep h k) y),
    fun w z => if ok : ∃ k, P (rep w.1 k) z then D₂ (w.2 (Classical.choose ok)) z
      else false, ?_⟩
  intro x y z hp hq
  have ok : ∃ k, P (rep (A x) k) z := by
    obtain ⟨i, hl, hr⟩ := hp
    obtain ⟨k, hk⟩ := cover x i hl
    exact ⟨k, i, hk, hr⟩
  dsimp only
  rw [dif_pos ok]
  have he := cuts _ y z (Classical.choose_spec ok) hq
  exact he.2.trans (he.1.symm.trans
    ((congrArg (fun c => D₁ c y z) (same x _)).trans (cuts x y z hp hq).1))

-- Elementary finite counting, so the check needs no external library.
private def Inj {X Y : Type} (f : X → Y) := ∀ x y, f x = f y → x = y
private def Emb (X Y : Type) := ∃ f : X → Y, Inj f

private theorem fin_le {n m : Nat} (f : Fin n → Fin m) (hf : Inj f) : n ≤ m := by
  induction n generalizing m with
  | zero => exact Nat.zero_le _
  | succ n ih =>
    cases m with
    | zero => exact Fin.elim0 (f 0)
    | succ m =>
      have ne (i : Fin n) : (f i.succ).val ≠ (f 0).val :=
        fun h => i.succ_ne_zero (hf _ _ (Fin.ext h))
      let g (i : Fin n) : Fin m :=
        ⟨if (f i.succ).val < (f 0).val then (f i.succ).val else (f i.succ).val - 1,
          by have := ne i; split <;> omega⟩
      apply Nat.succ_le_succ (ih g ?_)
      intro i j h
      apply Fin.succ_inj.mp
      apply hf
      apply Fin.ext
      have hi := ne i
      have hj := ne j
      have e := congrArg Fin.val h
      simp only [g] at e
      split at e <;> split at e <;> omega

private theorem small (X : Type) (n : Nat) : Emb X (Fin n) ∨ Emb (Fin (n + 1)) X := by
  classical
  induction n with
  | zero =>
    by_cases h : Nonempty X
    · exact Or.inr ⟨fun _ => Classical.choice h, fun i j _ => Fin.ext (by omega)⟩
    · exact Or.inl ⟨fun x => (h ⟨x⟩).elim, fun x _ _ => (h ⟨x⟩).elim⟩
  | succ n ih =>
    rcases ih with ⟨f, hf⟩ | ⟨f, hf⟩
    · exact Or.inl ⟨fun x => (f x).succ, fun x y e => hf x y (Fin.succ_inj.mp e)⟩
    by_cases onto : ∀ x, ∃ i, f i = x
    · refine Or.inl ⟨fun x => Classical.choose (onto x), ?_⟩
      intro x y e
      exact (Classical.choose_spec (onto x)).symm.trans
        ((congrArg f e).trans (Classical.choose_spec (onto y)))
    obtain ⟨x, hx⟩ := Classical.not_forall.mp onto
    refine Or.inr ⟨Fin.cases (motive := fun _ => X) x f, ?_⟩
    intro i j
    cases i using Fin.cases <;> cases j using Fin.cases
    · exact fun _ => rfl
    · exact fun e => (hx ⟨_, e.symm⟩).elim
    · exact fun e => (hx ⟨_, e⟩).elim
    · exact fun e => congrArg Fin.succ (hf _ _ e)

private def pair {n m : Nat} (i : Fin n) (j : Fin m) : Fin (n * m) :=
  ⟨j.val + i.val * m, by
    have e := Nat.mul_le_mul_right m i.isLt
    rw [Nat.succ_mul] at e
    omega⟩

private theorem pair_eq {n m : Nat} {i i' : Fin n} {j j' : Fin m}
    (h : pair i j = pair i' j') : i = i' ∧ j = j' := by
  have e : j.val + i.val * m = j'.val + i'.val * m := congrArg Fin.val h
  have hj := congrArg (· % m) e
  simp only [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt j.isLt,
    Nat.mod_eq_of_lt j'.isLt] at hj
  have hi := congrArg (· / m) e
  simp only [Nat.add_mul_div_right _ _ (show 0 < m by omega), Nat.div_eq_of_lt j.isLt,
    Nat.div_eq_of_lt j'.isLt, Nat.zero_add] at hi
  exact ⟨Fin.ext hi, Fin.ext hj⟩

private theorem wordCode (m n : Nat) : Emb (Fin n → Fin m) (Fin (m ^ n)) := by
  induction n with
  | zero =>
    rw [Nat.pow_zero]
    exact ⟨fun _ => 0, fun _ _ _ => funext fun i => Fin.elim0 i⟩
  | succ n ih =>
    rw [Nat.pow_succ]
    obtain ⟨enc, he⟩ := ih
    refine ⟨fun w => pair (enc (fun i => w i.succ)) (w 0), ?_⟩
    intro v w h
    obtain ⟨ht, hh⟩ := pair_eq h
    funext i
    cases i using Fin.cases with
    | zero => exact hh
    | succ i => exact congrFun (he _ _ ht) i

private theorem words (m n : Nat) : Emb (Fin (m ^ n)) (Fin n → Fin m) := by
  induction n with
  | zero =>
    rw [Nat.pow_zero]
    exact ⟨fun _ i => i.elim0, fun i j _ => Fin.ext (by omega)⟩
  | succ n ih =>
    rw [Nat.pow_succ]
    obtain ⟨dec, hd⟩ := ih
    have pos (i : Fin (m ^ n * m)) : 0 < m := by
      cases m with
      | zero => simp at i; exact i.elim0
      | succ => omega
    let lo (i : Fin (m ^ n * m)) : Fin m := ⟨i.val % m, Nat.mod_lt _ (pos i)⟩
    let hi (i : Fin (m ^ n * m)) : Fin (m ^ n) :=
      ⟨i.val / m, (Nat.div_lt_iff_lt_mul (pos i)).mpr i.isLt⟩
    refine ⟨fun i => Fin.cases (motive := fun _ => Fin m) (lo i) (dec (hi i)), ?_⟩
    intro i j h
    have a : i.val % m = j.val % m := congrArg Fin.val (congrFun h 0)
    have e : dec (hi i) = dec (hi j) := funext fun l => congrFun h l.succ
    have b : i.val / m = j.val / m := congrArg Fin.val (hd _ _ e)
    apply Fin.ext
    calc
      i.val = i.val % m + m * (i.val / m) := (Nat.mod_add_div _ _).symm
      _ = j.val % m + m * (j.val / m) := by rw [a, b]
      _ = j.val := Nat.mod_add_div _ _

/-- A first message and the ranks of the t possible entries determine x.
    For each first message and position those ranks fit in Fin (q / b).
    Fin (2^p) and Fin (2^q) are the two fixed-length message alphabets. -/
theorem tableBound {h t b p q : Nat} (hb : 0 < b)
    (A : (Fin t → Fin h) → Fin (2 ^ p))
    (B : Fin (2 ^ p) → Fin t → (Fin h → Fin b → Fin 2) → Fin (2 ^ q))
    (D : Fin (2 ^ q) → Fin t → Fin h → Fin b → Fin 2)
    (correct : ∀ x u V j, D (B (A x) u V) u (x u) j = V (x u) j) :
    h ^ t ≤ 2 ^ p * (q / b) ^ t := by
  classical
  let I (m : Fin (2 ^ p)) (u : Fin t) :=
    {i : Fin h // ∃ x, A x = m ∧ x u = i}
  have ranks (m u) : Emb (I m u) (Fin (q / b)) := by
    rcases small (I m u) (q / b) with ok | ⟨e, he⟩
    · exact ok
    -- Too many reachable indices would inject too many independent tables.
    let c := q / b + 1
    let idx (k : Fin c) := (e k).val
    have distinct : Inj idx := fun k l eq => he k l (Subtype.ext eq)
    obtain ⟨bits, hbits⟩ := words 2 b
    obtain ⟨rows, hrows⟩ := words (2 ^ b) c
    let V (n : Fin ((2 ^ b) ^ c)) (i : Fin h) : Fin b → Fin 2 :=
      if ok : ∃ k, idx k = i then bits (rows n (Classical.choose ok)) else fun _ => 0
    have atIdx (n k) : V n (idx k) = bits (rows n k) := by
      have ok : ∃ l, idx l = idx k := ⟨k, rfl⟩
      dsimp only [V]
      rw [dif_pos ok, distinct _ _ (Classical.choose_spec ok)]
    have inject : Inj (fun n => B m u (V n)) := by
      intro n n' eq
      apply hrows
      funext k
      apply hbits
      rw [← atIdx, ← atIdx]
      obtain ⟨x, hx, hu⟩ := (e k).property
      change x u = idx k at hu
      funext j
      have a := correct x u (V n) j
      have a' := correct x u (V n') j
      rw [hx, hu] at a a'
      exact a.symm.trans ((congrArg (fun r => D r u (idx k) j) eq).trans a')
    have bad := fin_le _ inject
    rw [← Nat.pow_mul, Nat.pow_le_pow_iff_right (by decide : 1 < 2), Nat.mul_comm] at bad
    have := (Nat.le_div_iff_mul_le hb).mpr bad
    unfold c at this
    omega
  let rank (m u) := Classical.choose (ranks m u)
  let labels (x : Fin t → Fin h) (u : Fin t) :=
    rank (A x) u ⟨x u, x, rfl, rfl⟩
  obtain ⟨enc, he⟩ := wordCode (q / b) t
  obtain ⟨dec, hd⟩ := words h t
  refine fin_le (fun i => pair (A (dec i)) (enc (labels (dec i)))) ?_
  intro i j eq
  obtain ⟨hm, hl⟩ := pair_eq eq
  apply hd
  funext u
  have same := congrFun (he _ _ hl) u
  have agree (x : Fin t → Fin h) (m : Fin (2 ^ p)) (hx : A x = m) :
      labels x u = rank m u ⟨x u, x, hx, rfl⟩ := by subst m; rfl
  rw [agree _ _ hm, agree (dec j) _ rfl] at same
  exact congrArg Subtype.val (Classical.choose_spec (ranks (A (dec j)) u) _ _ same)

/-- If all lists of k masks covered at most d of the n indices, a k-tuple
    could be stored using r union bits and k digits in base d. -/
theorem largeUnion {n r k d : Nat} (S : Fin n → Fin r → Prop)
    (many : 2 ^ r * d ^ k < n ^ k) :
    ∃ (s : Fin k → Fin n) (e : Fin (d + 1) → Fin n),
      (∀ a b, e a = e b → a = b) ∧
      ∀ a i, S (e a) i → ∃ j, S (s j) i := by
  classical
  let U (s : Fin k → Fin n) (i : Fin r) : Fin 2 :=
    if ∃ j, S (s j) i then 1 else 0
  let bucket (u : Fin r → Fin 2) :=
    {x : Fin n // (∃ s, U s = u) ∧ ∀ i, S x i → u i = 1}
  apply Classical.byContradiction
  intro none
  have code (u) : Emb (bucket u) (Fin d) := by
    rcases small (bucket u) d with ok | ⟨e, he⟩
    · exact ok
    obtain ⟨s, hs⟩ := (e 0).property.1
    apply False.elim
    apply none
    refine ⟨s, fun a => (e a).val, fun a b h => he a b (Subtype.ext h), ?_⟩
    intro a i h
    have bit := (e a).property.2 i h
    rw [← hs] at bit
    by_cases t : ∃ j, S (s j) i
    · exact t
    · simp [U, t] at bit
  let member (s : Fin k → Fin n) (j : Fin k) : bucket (U s) :=
    ⟨s j, ⟨s, rfl⟩, fun _ h => if_pos (Exists.intro j h)⟩
  obtain ⟨bits, hbits⟩ := wordCode 2 r
  obtain ⟨base, hbase⟩ := wordCode d k
  obtain ⟨tuples, ht⟩ := words n k
  let rank (s : Fin k → Fin n) (j : Fin k) :=
    Classical.choose (code (U s)) (member s j)
  let pack (s) := pair (bits (U s)) (base (rank s))
  have inj : Inj pack := by
    intro s s' eq
    obtain ⟨a, b⟩ := pair_eq eq
    have same := hbits _ _ a
    funext j
    have digit := congrFun (hbase _ _ b) j
    have align (t : Fin k → Fin n) (u : Fin r → Fin 2) (h : U t = u) :
        rank t j = Classical.choose (code u) (h ▸ member t j) := by subst u; rfl
    rw [align s _ same, align s' _ rfl] at digit
    have e := congrArg Subtype.val (Classical.choose_spec (code (U s')) _ _ digit)
    have val (t : Fin k → Fin n) (u : Fin r → Fin 2) (h : U t = u) :
        (h ▸ member t j : bucket u).val = t j := by subst u; rfl
    exact (val s _ same).symm.trans (e.trans (val s' _ rfl))
  exact (Nat.not_le.mpr many)
    (fin_le (fun i => pack (tuples i)) (fun i j e => ht i j (inj _ _ e)))

#print axioms relay
#print axioms tableBound
#print axioms largeUnion

end ChainCheck
