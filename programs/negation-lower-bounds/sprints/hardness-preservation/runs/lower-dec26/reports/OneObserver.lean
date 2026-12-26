import Std

namespace OneObserver

variable {I J : Type}

/-- "hit i" is the response to winner i. "loss xs" lists the possible
    response vectors to losses supported on the rows xs. -/
theorem extract (hit : I → J → Bool) (loss : List I → (J → Bool) → Prop)
    (empty : ∀ xs, ∃ v, loss xs v)
    (shrink : ∀ {xs ys v}, ys ⊆ xs → loss ys v → loss xs v)
    (join : ∀ {xs ys zs v w}, xs.Nodup → (ys ++ zs).Perm xs →
      loss ys v → loss zs w →
      ∃ u, loss xs u ∧ (∀ j, v j = true → u j = true) ∧
        (∀ j, w j = true → u j = true))
    (k : Nat) (js : List J) (xs : List I) (distinct : xs.Nodup)
    (many : js.length * k ≤ xs.length)
    (pool : I → Prop) (one : ∃ i, pool i) (avail : ∀ i ∈ xs, pool i)
    (sep : ∀ i, pool i → ∀ v, loss xs v →
      ∃ j ∈ js, hit i j = true ∧ v j = false) :
    ∃ j ∈ js, ∃ ys : List I, ys ⊆ xs ∧ ys.Nodup ∧ ys.length = k ∧
      (∀ i ∈ ys, hit i j = true) ∧ ∀ v, loss ys v → v j = false := by
  induction js generalizing xs pool with
  | nil =>
    obtain ⟨i, hi⟩ := one
    obtain ⟨v, hv⟩ := empty xs
    obtain ⟨j, hj, _⟩ := sep i hi v hv
    exact False.elim (List.not_mem_nil hj)
  | cons j js ih =>
    let p := fun i => hit i j
    let us := xs.filter p
    let ys := us.take k
    let zs := us.drop k ++ xs.filter (fun i => !(p i))
    have part : (ys ++ zs).Perm xs := by
      unfold ys zs
      rw [← List.append_assoc, List.take_append_drop]
      exact List.filter_append_perm p xs
    have dp := List.pairwise_append.mp (part.nodup_iff.mpr distinct)
    have subY : ys ⊆ xs := fun _ hi => part.subset (List.mem_append.mpr (.inl hi))
    have subZ : zs ⊆ xs := fun _ hi => part.subset (List.mem_append.mpr (.inr hi))
    have size := part.length_eq
    rw [List.length_append] at size
    rw [List.length_cons, Nat.succ_mul] at many
    have count : ys.length = min k us.length := List.length_take
    have step : js.length * k ≤ zs.length := by omega
    have wins : ∀ i ∈ ys, hit i j = true := by
      intro i hi
      exact (List.mem_filter.mp ((List.take_sublist k us).subset hi)).2
    by_cases done : ys.length = k ∧ ∀ v, loss ys v → v j = false
    · exact ⟨j, List.mem_cons_self, ys, subY, dp.1, done.1, wins, done.2⟩
    have recur : ∃ q : I → Prop, (∃ i, q i) ∧ (∀ i ∈ zs, q i) ∧
        ∀ i, q i → ∀ v, loss zs v → ∃ d ∈ js, hit i d = true ∧ v d = false := by
      by_cases small : us.length < k
      · refine ⟨fun i => i ∈ zs, List.exists_mem_of_ne_nil _ (List.ne_nil_of_length_pos (by omega)),
          fun _ h => h, ?_⟩
        intro i hi v hv
        have off : hit i j ≠ true := by
          intro on
          have hiy : i ∈ ys := by
            unfold ys
            rw [List.take_of_length_le (by omega)]
            exact List.mem_filter.mpr ⟨subZ hi, on⟩
          exact dp.2.2 i hiy i hi rfl
        obtain ⟨d, hd, yes, no⟩ := sep i (avail i (subZ hi)) v (shrink subZ hv)
        exact ⟨d, (List.mem_cons.mp hd).resolve_left (by rintro rfl; exact off yes), yes, no⟩
      · by_cases bad : ∃ w, loss ys w ∧ w j = true
        · obtain ⟨w, hw, hj⟩ := bad
          refine ⟨pool, one, fun i hi => avail i (subZ hi), ?_⟩
          intro i hi v hv
          obtain ⟨u, hu, h1, h2⟩ := join distinct part hw hv
          obtain ⟨d, hd, yes, no⟩ := sep i hi u hu
          have ne : d ≠ j := by
            rintro rfl
            exact absurd (h1 d hj) (by simp [no])
          refine ⟨d, (List.mem_cons.mp hd).resolve_left ne, yes, ?_⟩
          cases h : v d with
          | false => rfl
          | true => exact absurd (h2 d h) (by simp [no])
        · exfalso
          apply done
          refine ⟨by omega, ?_⟩
          intro v hv
          cases h : v j with
          | false => rfl
          | true => exact False.elim (bad ⟨v, hv, h⟩)
    obtain ⟨q, a, b, c⟩ := recur
    obtain ⟨d, hd, ws, sw, dw, lw, pos, neg⟩ := ih zs dp.2.1 step q a b c
    exact ⟨d, List.mem_cons.mpr (.inr hd), ws, List.Subset.trans sw subZ, dw, lw, pos, neg⟩

#print axioms extract
end OneObserver
